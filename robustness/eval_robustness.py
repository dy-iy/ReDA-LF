"""One-click robustness evaluation across all 7 ResCo-LF benchmarks.

Evaluates three layers of ResCo-LF's labeling & distillation mechanism on
pre-generated perturbed test sets (typo, symbol, truncate, distractor at 10%/20%):
  1. rules : Frozen ResCo-LF labeling functions (lfs.py) + simple majority voting
  2. lr    : Saved downstream TF-IDF + Logistic Regression (model.joblib)
  3. bert  : Saved downstream fine-tuned BERT (bert_base_cased_results/model)

Zero LLM API calls and zero retraining required. For BERT, unperturbed rows
reuse the exact saved clean predictions from test_predictions.csv (verified
1-to-1 on IDs & gold labels), accelerating inference by 5x-10x with bit-exact
equivalence.

Examples:
  # Run all 3 layers (in your ML/PyTorch environment):
  python eval_robustness.py

  # Run specific layers (results merge incrementally into robustness_summary.json):
  python eval_robustness.py --layers rules,lr
  python eval_robustness.py --layers bert --device cuda --batch-size 64
"""

from __future__ import annotations

import argparse
from contextlib import nullcontext
import csv
import importlib.util
import json
from pathlib import Path
import time
from typing import Any

import numpy as np


ROBUSTNESS_DIR = Path(__file__).resolve().parent
ROOT_DIR = ROBUSTNESS_DIR.parent
BENCHMARK_DIR = ROOT_DIR / "benchmark"

TASKS: list[tuple[str, str, str]] = [
    ("SMS", "sms", "v8"),
    ("YouTube", "youtube", "v5"),
    ("IMDb", "imdb", "v4"),
    ("Yelp", "yelp", "v7"),
    ("AGNews", "agnews", "v7"),
    ("EDOS", "edos", "v10"),
    ("YCS", "ytcollusion", "v7"),
]

BENCHMARK_FOLDER_MAP: dict[str, str] = {
    "SMS": "SMS",
    "YouTube": "YouTube",
    "IMDb": "IMDb",
    "Yelp": "Yelp",
    "AGNews": "AGnews",
    "EDOS": "EDOS",
    "YCS": "Youtube_Collusion_Scam",
}

PERTURBATIONS = ("typo", "symbol", "truncate", "distractor")
LEVELS = ("10", "20")
CONDITIONS = ("clean",) + tuple(f"{p}_{lvl}" for p in PERTURBATIONS for lvl in LEVELS)


# ---------------------------------------------------------------------------
# Data & LF helpers
# ---------------------------------------------------------------------------

def load_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_lfs(lfs_path: Path):
    spec = importlib.util.spec_from_file_location(f"lfs_{lfs_path.parent.parent.name}", lfs_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load LF module from {lfs_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "LFS"):
        raise AttributeError(f"{lfs_path} does not expose LFS")
    return list(module.LFS)


def run_rules_simple_vote(texts: list[str], lfs: list[Any], num_classes: int) -> tuple[np.ndarray, np.ndarray]:
    """Apply frozen LFs and aggregate with K-class simple majority voting."""
    n = len(texts)
    m = len(lfs)
    L = np.empty((n, m), dtype=np.int16)
    for j, lf in enumerate(lfs):
        L[:, j] = [int(lf(t)) for t in texts]

    counts = np.column_stack([(L == c).sum(axis=1) for c in range(num_classes)])
    max_counts = counts.max(axis=1)
    n_max = (counts == max_counts[:, None]).sum(axis=1)
    preds = counts.argmax(axis=1).astype(np.int16)
    preds[(max_counts == 0) | (n_max > 1)] = -1
    return preds, L


def compute_vote_stats(L: np.ndarray, preds: np.ndarray, gold: np.ndarray) -> dict[str, float]:
    n = len(gold)
    lf_cov = float((L != -1).any(axis=1).mean())
    out_cov = float((preds != -1).mean())
    # Conflict: sample receives >=2 distinct non-abstain class labels
    distinct_non_abstain = np.array([len(set(row[row != -1].tolist())) for row in L], dtype=np.int16)
    conflict = float((distinct_non_abstain > 1).mean())
    cov_mask = preds != -1
    cov_acc = float((preds[cov_mask] == gold[cov_mask]).mean()) if cov_mask.any() else 0.0
    return {
        "lf_coverage": lf_cov,
        "output_coverage": out_cov,
        "conflict_rate": conflict,
        "covered_accuracy": cov_acc,
        "n_covered": int(cov_mask.sum()),
        "n_total": int(n),
    }


def compute_classification_metrics(gold: np.ndarray, preds: np.ndarray, num_classes: int) -> dict[str, float]:
    """Exact ResCo-LF metric definition: abstention (-1) counts as FN for true class."""
    gold = np.asarray(gold, dtype=np.int64)
    preds = np.asarray(preds, dtype=np.int64)
    acc = float((gold == preds).mean()) if len(gold) else 0.0
    f1s = []
    for c in range(num_classes):
        tp = int(((gold == c) & (preds == c)).sum())
        fp = int(((gold != c) & (preds == c)).sum())
        fn = int(((gold == c) & (preds != c)).sum())
        denom = 2 * tp + fp + fn
        f1s.append(2.0 * tp / denom if denom > 0 else 0.0)
    return {
        "macro_f1": float(np.mean(f1s)),
        "accuracy": acc,
    }


def summarize_condition(
    gold: np.ndarray,
    preds_clean: np.ndarray,
    preds_cur: np.ndarray,
    num_classes: int,
    pert_mask: np.ndarray | None,
    L_clean: np.ndarray | None = None,
    L_cur: np.ndarray | None = None,
) -> dict[str, Any]:
    clean_m = compute_classification_metrics(gold, preds_clean, num_classes)
    cur_m = compute_classification_metrics(gold, preds_cur, num_classes)
    full: dict[str, Any] = {
        "macro_f1": cur_m["macro_f1"],
        "accuracy": cur_m["accuracy"],
        "delta_macro_f1": cur_m["macro_f1"] - clean_m["macro_f1"],
        "delta_accuracy": cur_m["accuracy"] - clean_m["accuracy"],
        "flip_rate": float((preds_cur != preds_clean).mean()),
    }
    if L_cur is not None and L_clean is not None:
        v_clean = compute_vote_stats(L_clean, preds_clean, gold)
        v_cur = compute_vote_stats(L_cur, preds_cur, gold)
        full.update(
            {
                "lf_coverage": v_cur["lf_coverage"],
                "output_coverage": v_cur["output_coverage"],
                "conflict_rate": v_cur["conflict_rate"],
                "covered_accuracy": v_cur["covered_accuracy"],
                "delta_lf_coverage": v_cur["lf_coverage"] - v_clean["lf_coverage"],
                "delta_output_coverage": v_cur["output_coverage"] - v_clean["output_coverage"],
                "delta_covered_accuracy": v_cur["covered_accuracy"] - v_clean["covered_accuracy"],
            }
        )

    out: dict[str, Any] = {"full": full}

    if pert_mask is not None and bool(pert_mask.any()):
        g_p = gold[pert_mask]
        pc_p = preds_clean[pert_mask]
        pq_p = preds_cur[pert_mask]
        cm_p = compute_classification_metrics(g_p, pc_p, num_classes)
        qm_p = compute_classification_metrics(g_p, pq_p, num_classes)
        pslice: dict[str, Any] = {
            "n_perturbed": int(pert_mask.sum()),
            "clean_macro_f1": cm_p["macro_f1"],
            "pert_macro_f1": qm_p["macro_f1"],
            "delta_macro_f1": qm_p["macro_f1"] - cm_p["macro_f1"],
            "clean_accuracy": cm_p["accuracy"],
            "pert_accuracy": qm_p["accuracy"],
            "delta_accuracy": qm_p["accuracy"] - cm_p["accuracy"],
            "flip_rate": float((pq_p != pc_p).mean()),
            "correct_to_wrong_rate": float(((pc_p == g_p) & (pq_p != g_p) & (pq_p != -1)).mean()),
        }
        if L_cur is not None and L_clean is not None:
            vc_p = compute_vote_stats(L_clean[pert_mask], pc_p, g_p)
            vq_p = compute_vote_stats(L_cur[pert_mask], pq_p, g_p)
            pslice.update(
                {
                    "clean_output_coverage": vc_p["output_coverage"],
                    "pert_output_coverage": vq_p["output_coverage"],
                    "delta_output_coverage": vq_p["output_coverage"] - vc_p["output_coverage"],
                    "clean_covered_accuracy": vc_p["covered_accuracy"],
                    "pert_covered_accuracy": vq_p["covered_accuracy"],
                    "delta_covered_accuracy": vq_p["covered_accuracy"] - vc_p["covered_accuracy"],
                    # Valid -> Abstain (graceful abstention) vs Correct -> Wrong (harmful flip)
                    "safe_abstain_rate": float(((pc_p != -1) & (pq_p == -1)).mean()),
                    "correct_to_abstain_rate": float(((pc_p == g_p) & (pq_p == -1)).mean()),
                    "abstain_to_wrong_rate": float(((pc_p == -1) & (pq_p != -1) & (pq_p != g_p)).mean()),
                }
            )
        out["perturbed_slice"] = pslice

    return out


# ---------------------------------------------------------------------------
# Layer evaluators: LR & BERT
# ---------------------------------------------------------------------------

def eval_lr_predictions(model_path: Path, texts: list[str]) -> np.ndarray:
    import joblib

    pipeline = joblib.load(model_path)
    return np.asarray(pipeline.predict(texts), dtype=np.int64)


def load_saved_bert_clean_preds(
    bert_dir: Path, clean_rows: list[dict[str, Any]], class_order: list[str]
) -> np.ndarray:
    c2i = {c: i for i, c in enumerate(class_order)}
    csv_path = bert_dir / "test_predictions.csv"
    with csv_path.open("r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != len(clean_rows):
        raise ValueError(f"Row count mismatch in {csv_path}: {len(rows)} vs {len(clean_rows)}")
    preds = np.empty(len(rows), dtype=np.int64)
    for i, (r_clean, r_csv) in enumerate(zip(clean_rows, rows)):
        if not r_csv["id"].endswith(str(r_clean["id"])):
            raise ValueError(f"ID mismatch at row {i}: {r_csv['id']} vs {r_clean['id']}")
        if c2i[r_csv["gold"]] != int(r_clean["label"]):
            raise ValueError(f"Gold label mismatch at row {i} in {csv_path}")
        preds[i] = c2i[r_csv["prediction"]]
    return preds


def encode_for_bert(
    texts: list[str], tokenizer: Any, max_length: int, truncation_mode: str
) -> list[dict[str, list[int]]]:
    records: list[dict[str, list[int]]] = []
    if truncation_mode == "head_tail":
        budget = max_length - 2
        head = (budget + 1) // 2
        tail = budget - head
        for start in range(0, len(texts), 128):
            encoded = tokenizer(
                texts[start : start + 128],
                add_special_tokens=False,
                truncation=False,
                return_attention_mask=False,
                return_token_type_ids=False,
                verbose=False,
            )
            for ids in encoded["input_ids"]:
                if len(ids) > budget:
                    ids = ids[:head] + ids[-tail:]
                records.append({"input_ids": [tokenizer.cls_token_id, *ids, tokenizer.sep_token_id]})
    else:
        for start in range(0, len(texts), 128):
            encoded = tokenizer(
                texts[start : start + 128],
                truncation=True,
                max_length=max_length,
                return_attention_mask=False,
                return_token_type_ids=False,
            )
            for ids in encoded["input_ids"]:
                records.append({"input_ids": ids})
    return records


def predict_bert_texts(
    texts: list[str],
    model: Any,
    tokenizer: Any,
    max_length: int,
    truncation_mode: str,
    device: Any,
    batch_size: int,
) -> np.ndarray:
    import torch
    from torch.utils.data import DataLoader
    from transformers import DataCollatorWithPadding

    if not texts:
        return np.empty(0, dtype=np.int64)

    records = encode_for_bert(texts, tokenizer, max_length, truncation_mode)
    collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8 if device.type == "cuda" else None)
    loader = DataLoader(
        records,
        batch_size=batch_size,
        shuffle=False,
        collate_fn=collator,
        num_workers=0,
        pin_memory=(device.type == "cuda"),
    )
    use_amp = device.type == "cuda"
    amp_dtype = torch.bfloat16 if (use_amp and torch.cuda.is_bf16_supported()) else torch.float16
    ctx = (lambda: torch.autocast("cuda", dtype=amp_dtype)) if use_amp else nullcontext

    preds = []
    model.eval()
    with torch.inference_mode():
        for batch in loader:
            with ctx():
                logits = model(**{k: v.to(device) for k, v in batch.items()}).logits
            preds.append(logits.argmax(dim=-1).cpu().numpy())
    return np.concatenate(preds).astype(np.int64)


# ---------------------------------------------------------------------------
# Aggregation & Markdown report generation
# ---------------------------------------------------------------------------

def build_macro_summary(results: dict[str, Any]) -> dict[str, Any]:
    """Compute cross-task averages for every layer & condition."""
    summary: dict[str, Any] = {}
    layers_present = sorted({layer for tdata in results.values() for layer in tdata.get("layers", {})})
    for layer in layers_present:
        layer_summary: dict[str, Any] = {}
        for cond in CONDITIONS:
            task_entries = [
                tdata["layers"][layer][cond]
                for tdata in results.values()
                if layer in tdata.get("layers", {}) and cond in tdata["layers"][layer]
            ]
            if not task_entries:
                continue
            full_keys = [k for k in task_entries[0]["full"].keys() if isinstance(task_entries[0]["full"][k], (int, float))]
            cond_avg: dict[str, Any] = {
                "n_tasks": len(task_entries),
                "full": {k: float(np.mean([e["full"][k] for e in task_entries])) for k in full_keys},
            }
            if all("perturbed_slice" in e for e in task_entries):
                p_keys = [
                    k
                    for k in task_entries[0]["perturbed_slice"].keys()
                    if isinstance(task_entries[0]["perturbed_slice"][k], (int, float))
                ]
                cond_avg["perturbed_slice"] = {
                    k: float(np.mean([e["perturbed_slice"][k] for e in task_entries])) for k in p_keys
                }
            layer_summary[cond] = cond_avg
        summary[layer] = layer_summary
    return summary


def write_markdown_report(summary_data: dict[str, Any], out_path: Path) -> None:
    avg = summary_data["averages"]
    tasks_data = summary_data["tasks"]
    layers = [l for l in ("rules", "lr", "bert") if l in avg]
    layer_titles = {"rules": "ResCo-LF Rules (Vote)", "lr": "ResCo-LF + LR", "bert": "ResCo-LF + BERT"}

    lines: list[str] = [
        "# ResCo-LF Perturbation Robustness Evaluation Summary",
        "",
        "## 1. 7-Task Average — Full Test Set (10% / 20% Corpus Noise)",
        "",
        "| Condition | " + " | ".join(f"{layer_titles[l]} F1 (Δ)" for l in layers) + " | Rules Cov. (Δ) | Rules Cov.Acc (Δ) |",
        "| :--- | " + " | ".join(":---:" for _ in layers) + " | :---: | :---: |",
    ]
    for cond in CONDITIONS:
        row = [cond]
        for l in layers:
            e = avg[l].get(cond, {}).get("full")
            if not e:
                row.append("—")
            elif cond == "clean":
                row.append(f"{e['macro_f1']*100:.2f}")
            else:
                row.append(f"{e['macro_f1']*100:.2f} ({e['delta_macro_f1']*100:+.2f})")
        re_full = avg.get("rules", {}).get(cond, {}).get("full")
        if re_full:
            if cond == "clean":
                row.append(f"{re_full['output_coverage']*100:.2f}")
                row.append(f"{re_full['covered_accuracy']*100:.2f}")
            else:
                row.append(f"{re_full['output_coverage']*100:.2f} ({re_full['delta_output_coverage']*100:+.2f})")
                row.append(f"{re_full['covered_accuracy']*100:.2f} ({re_full['delta_covered_accuracy']*100:+.2f})")
        else:
            row.extend(["—", "—"])
        lines.append("| " + " | ".join(row) + " |")

    lines.extend(
        [
            "",
            "## 2. 7-Task Average — 100% Perturbed Slice (`perturbed == True`, 20% Level)",
            "",
            "| Perturbation (20% slice) | "
            + " | ".join(f"{layer_titles[l]} ΔF1 / Flip%" for l in layers)
            + " | Rules Safe-Abstain% / Correct→Wrong% |",
            "| :--- | " + " | ".join(":---:" for _ in layers) + " | :---: |",
        ]
    )
    for p in PERTURBATIONS:
        cond = f"{p}_20"
        row = [p]
        for l in layers:
            ps = avg[l].get(cond, {}).get("perturbed_slice")
            if not ps:
                row.append("—")
            else:
                row.append(f"{ps['delta_macro_f1']*100:+.2f} pp / {ps['flip_rate']*100:.2f}%")
        rps = avg.get("rules", {}).get(cond, {}).get("perturbed_slice")
        if rps:
            row.append(f"{rps['safe_abstain_rate']*100:.2f}% / {rps['correct_to_wrong_rate']*100:.2f}%")
        else:
            row.append("—")
        lines.append("| " + " | ".join(row) + " |")

    for l in layers:
        lines.extend(
            [
                "",
                f"## 3. Per-Task Breakdown — {layer_titles[l]} (Full Test Macro-F1 %)",
                "",
                "| Task | " + " | ".join(CONDITIONS) + " |",
                "| :--- | " + " | ".join(":---:" for _ in CONDITIONS) + " |",
            ]
        )
        for task_name, _, _ in TASKS:
            tdata = tasks_data.get(task_name, {}).get("layers", {}).get(l, {})
            if not tdata:
                continue
            vals = [f"{tdata[c]['full']['macro_f1']*100:.2f}" if c in tdata else "—" for c in CONDITIONS]
            lines.append(f"| {task_name} | " + " | ".join(vals) + " |")

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate ResCo-LF robustness across rules, LR, and BERT.")
    parser.add_argument("--layers", default="rules,lr,bert", help="Comma-separated subset of: rules,lr,bert")
    parser.add_argument("--tasks", default="", help="Optional comma-separated subset of task names (e.g., SMS,YouTube)")
    parser.add_argument("--device", default="auto", choices=("auto", "cuda", "cpu"), help="Device for BERT inference")
    parser.add_argument("--batch-size", type=int, default=64, help="Batch size for BERT inference")
    parser.add_argument(
        "--no-bert-cache",
        action="store_true",
        help="Run BERT on all clean & perturbed rows instead of splicing cached clean predictions",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=ROBUSTNESS_DIR / "robustness_summary.json",
        help="Path to JSON summary (merges incrementally with existing layers)",
    )
    parser.add_argument(
        "--out-md",
        type=Path,
        default=ROBUSTNESS_DIR / "robustness_summary.md",
        help="Path to Markdown summary report",
    )
    args = parser.parse_args()

    selected_layers = [s.strip().lower() for s in args.layers.split(",") if s.strip()]
    valid_layers = {"rules", "lr", "bert"}
    if not selected_layers or any(l not in valid_layers for l in selected_layers):
        raise ValueError(f"--layers must be a subset of {valid_layers}, got {selected_layers}")

    task_filter = {s.strip() for s in args.tasks.split(",") if s.strip()} if args.tasks else None
    selected_tasks = [t for t in TASKS if not task_filter or t[0] in task_filter]

    # Load existing summary to allow incremental layer execution across environments
    if args.out_json.is_file():
        existing = json.loads(args.out_json.read_text(encoding="utf-8"))
        all_results: dict[str, Any] = existing.get("tasks", {})
    else:
        all_results = {}

    bert_device = None
    if "bert" in selected_layers:
        import torch

        bert_device = (
            torch.device("cuda" if torch.cuda.is_available() else "cpu")
            if args.device == "auto"
            else torch.device(args.device)
        )
        print(f"[BERT] Using device: {bert_device}", flush=True)

    t0_all = time.monotonic()

    for task_name, r_folder, ver in selected_tasks:
        b_folder = BENCHMARK_FOLDER_MAP[task_name]
        ver_dir = BENCHMARK_DIR / b_folder / "versions" / ver
        r_dir = ROBUSTNESS_DIR / r_folder
        sv_dir = ver_dir / "simple_vote"
        bert_dir = sv_dir / "bert_base_cased_results"
        lr_model_path = sv_dir / "tfidf_lr_results" / "model.joblib"

        cfg = json.loads((bert_dir / "run_config.json").read_text(encoding="utf-8"))
        class_order: list[str] = cfg["class_order"]
        num_classes = len(class_order)
        max_length = int(cfg["max_length"])
        truncation_mode = str(cfg.get("truncation", "longest_first"))

        clean_rows = load_jsonl(r_dir / "test_clean.jsonl")
        clean_texts = [r["text"] for r in clean_rows]
        gold = np.asarray([int(r["label"]) for r in clean_rows], dtype=np.int64)

        cond_rows: dict[str, list[dict[str, Any]]] = {"clean": clean_rows}
        for cond in CONDITIONS[1:]:
            cond_rows[cond] = load_jsonl(r_dir / f"test_{cond}.jsonl")

        task_entry = all_results.setdefault(
            task_name,
            {
                "version": ver,
                "n_test": len(clean_rows),
                "num_classes": num_classes,
                "layers": {},
            },
        )
        print(f"\n=== {task_name} ({ver}, N={len(clean_rows)}, K={num_classes}) ===", flush=True)

        # ---- Layer 1: Frozen Rules + Simple Vote ----
        if "rules" in selected_layers:
            t0 = time.monotonic()
            lfs = load_lfs(ver_dir / "lfs.py")
            preds_clean, L_clean = run_rules_simple_vote(clean_texts, lfs, num_classes)
            # Cache perturbed text evaluations within this task (handles nested 10%/20% subsets)
            rule_cache: dict[str, tuple[int, np.ndarray]] = {}
            layer_res: dict[str, Any] = {}
            for cond in CONDITIONS:
                rows = cond_rows[cond]
                if cond == "clean":
                    preds_cur, L_cur, pmask = preds_clean, L_clean, None
                else:
                    pmask = np.asarray([bool(r.get("perturbed", False)) for r in rows], dtype=bool)
                    diff_idx = [i for i, r in enumerate(rows) if r["text"] != clean_texts[i]]
                    preds_cur = preds_clean.copy()
                    L_cur = L_clean.copy()
                    if diff_idx:
                        uncached_texts = list({rows[i]["text"] for i in diff_idx if rows[i]["text"] not in rule_cache})
                        if uncached_texts:
                            u_preds, u_L = run_rules_simple_vote(uncached_texts, lfs, num_classes)
                            for ut, up, urow in zip(uncached_texts, u_preds, u_L):
                                rule_cache[ut] = (int(up), urow)
                        for i in diff_idx:
                            cp, crow = rule_cache[rows[i]["text"]]
                            preds_cur[i] = cp
                            L_cur[i] = crow
                layer_res[cond] = summarize_condition(gold, preds_clean, preds_cur, num_classes, pmask, L_clean, L_cur)
            task_entry["layers"]["rules"] = layer_res
            print(
                f"  [rules] clean F1={layer_res['clean']['full']['macro_f1']*100:.2f}%, "
                f"cov={layer_res['clean']['full']['output_coverage']*100:.2f}%, "
                f"covAcc={layer_res['clean']['full']['covered_accuracy']*100:.2f}% "
                f"({time.monotonic()-t0:.1f}s)",
                flush=True,
            )

        # ---- Layer 2: Saved TF-IDF + Logistic Regression ----
        if "lr" in selected_layers:
            t0 = time.monotonic()
            import joblib

            pipeline = joblib.load(lr_model_path)
            preds_clean = np.asarray(pipeline.predict(clean_texts), dtype=np.int64)
            lr_cache: dict[str, int] = {}
            layer_res = {}
            for cond in CONDITIONS:
                rows = cond_rows[cond]
                if cond == "clean":
                    preds_cur, pmask = preds_clean, None
                else:
                    pmask = np.asarray([bool(r.get("perturbed", False)) for r in rows], dtype=bool)
                    diff_idx = [i for i, r in enumerate(rows) if r["text"] != clean_texts[i]]
                    preds_cur = preds_clean.copy()
                    if diff_idx:
                        uncached_texts = list({rows[i]["text"] for i in diff_idx if rows[i]["text"] not in lr_cache})
                        if uncached_texts:
                            u_preds = np.asarray(pipeline.predict(uncached_texts), dtype=np.int64)
                            for ut, up in zip(uncached_texts, u_preds):
                                lr_cache[ut] = int(up)
                        for i in diff_idx:
                            preds_cur[i] = lr_cache[rows[i]["text"]]
                layer_res[cond] = summarize_condition(gold, preds_clean, preds_cur, num_classes, pmask)
            task_entry["layers"]["lr"] = layer_res
            print(
                f"  [lr]    clean F1={layer_res['clean']['full']['macro_f1']*100:.2f}%, "
                f"acc={layer_res['clean']['full']['accuracy']*100:.2f}% "
                f"({time.monotonic()-t0:.1f}s)",
                flush=True,
            )

        # ---- Layer 3: Saved Fine-Tuned BERT ----
        if "bert" in selected_layers:
            t0 = time.monotonic()
            import torch
            from transformers import AutoModelForSequenceClassification, AutoTokenizer

            model_dir = bert_dir / "model"
            tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
            model = AutoModelForSequenceClassification.from_pretrained(model_dir, local_files_only=True)
            model.to(bert_device)

            if args.no_bert_cache:
                preds_clean = predict_bert_texts(
                    clean_texts, model, tokenizer, max_length, truncation_mode, bert_device, args.batch_size
                )
            else:
                preds_clean = load_saved_bert_clean_preds(bert_dir, clean_rows, class_order)
                # Quick 16-sample consistency check against loaded checkpoint
                check_n = min(16, len(clean_texts))
                check_preds = predict_bert_texts(
                    clean_texts[:check_n], model, tokenizer, max_length, truncation_mode, bert_device, args.batch_size
                )
                mismatch = int((check_preds != preds_clean[:check_n]).sum())
                if mismatch > 0:
                    print(
                        f"  [bert]  WARNING: {mismatch}/{check_n} sanity diffs vs cached CSV; "
                        f"falling back to full clean inference.",
                        flush=True,
                    )
                    preds_clean = predict_bert_texts(
                        clean_texts, model, tokenizer, max_length, truncation_mode, bert_device, args.batch_size
                    )

            bert_cache: dict[str, int] = {}
            layer_res = {}
            for cond in CONDITIONS:
                rows = cond_rows[cond]
                if cond == "clean":
                    preds_cur, pmask = preds_clean, None
                else:
                    pmask = np.asarray([bool(r.get("perturbed", False)) for r in rows], dtype=bool)
                    if args.no_bert_cache:
                        preds_cur = predict_bert_texts(
                            [r["text"] for r in rows],
                            model,
                            tokenizer,
                            max_length,
                            truncation_mode,
                            bert_device,
                            args.batch_size,
                        )
                    else:
                        # Only infer modified & uncached texts; splice exact cached clean predictions elsewhere
                        diff_idx = [i for i, r in enumerate(rows) if r["text"] != clean_texts[i]]
                        preds_cur = preds_clean.copy()
                        if diff_idx:
                            uncached_texts = list({rows[i]["text"] for i in diff_idx if rows[i]["text"] not in bert_cache})
                            if uncached_texts:
                                u_preds = predict_bert_texts(
                                    uncached_texts,
                                    model,
                                    tokenizer,
                                    max_length,
                                    truncation_mode,
                                    bert_device,
                                    args.batch_size,
                                )
                                for ut, up in zip(uncached_texts, u_preds):
                                    bert_cache[ut] = int(up)
                            for i in diff_idx:
                                preds_cur[i] = bert_cache[rows[i]["text"]]
                layer_res[cond] = summarize_condition(gold, preds_clean, preds_cur, num_classes, pmask)

            task_entry["layers"]["bert"] = layer_res
            del model
            if bert_device.type == "cuda":
                torch.cuda.empty_cache()
            print(
                f"  [bert]  clean F1={layer_res['clean']['full']['macro_f1']*100:.2f}%, "
                f"acc={layer_res['clean']['full']['accuracy']*100:.2f}% "
                f"({time.monotonic()-t0:.1f}s)",
                flush=True,
            )

    summary_data = {
        "tasks": all_results,
        "averages": build_macro_summary(all_results),
    }
    args.out_json.write_text(json.dumps(summary_data, indent=2, ensure_ascii=False), encoding="utf-8")
    write_markdown_report(summary_data, args.out_md)
    print(f"\nDone in {time.monotonic()-t0_all:.1f}s.", flush=True)
    print(f"Saved JSON: {args.out_json}", flush=True)
    print(f"Saved MD:   {args.out_md}", flush=True)


if __name__ == "__main__":
    main()
