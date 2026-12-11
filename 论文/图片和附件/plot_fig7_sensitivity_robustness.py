"""Generate ACL-style Figure 7: (a) Dev-Set Size Sensitivity & (b) Perturbation Robustness.

Harmonized with fig_pareto_frontier.png and fig_iteration_dynamics.png.
Reads verified robustness metrics directly from d:/ResCo_LF/robustness/robustness_summary.json.
"""

import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


OUT_DIR = Path(__file__).resolve().parent
ROB_JSON = OUT_DIR.parents[1] / "robustness" / "robustness_summary.json"


def configure_style(lang: str) -> None:
    plt.rcParams.update(plt.rcParamsDefault)
    if lang == "en":
        plt.rcParams.update(
            {
                "font.family": "serif",
                "font.serif": ["Times New Roman", "STIXGeneral", "DejaVu Serif"],
                "mathtext.fontset": "stix",
                "axes.edgecolor": "#334155",
                "axes.linewidth": 0.9,
                "xtick.color": "#1E293B",
                "ytick.color": "#1E293B",
                "text.color": "#0F172A",
                "pdf.fonttype": 42,
                "ps.fonttype": 42,
            }
        )
    else:
        plt.rcParams.update(
            {
                "font.family": "sans-serif",
                "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
                "axes.unicode_minus": False,
                "axes.edgecolor": "#334155",
                "axes.linewidth": 0.9,
                "xtick.color": "#1E293B",
                "ytick.color": "#1E293B",
                "text.color": "#0F172A",
                "pdf.fonttype": 42,
                "ps.fonttype": 42,
            }
        )


def draw_fig7(lang: str = "en") -> None:
    configure_style(lang)

    rob = json.loads(ROB_JSON.read_text(encoding="utf-8"))["averages"]

    # Palette harmonized with fig_pareto_frontier.png & fig_iteration_dynamics.png
    C_RED = "#C0392B"
    C_CORAL = "#E07A5F"
    C_NAVY = "#1D4E89"
    C_SLATE_BLUE = "#7FA6CC"
    C_AMBER = "#D97706"
    C_TEAL = "#1F7A54"

    fig, (ax1, ax2) = plt.subplots(
        1,
        2,
        figsize=(10.6, 3.65),
        dpi=300,
        gridspec_kw={"wspace": 0.22, "width_ratios": [1.0, 1.12]},
    )
    fig.patch.set_facecolor("white")

    # =========================================================================
    # Panel (a): Dev-Set Size Sensitivity (4-Task Average, Uniform 4-Round)
    # =========================================================================
    x_dev = np.arange(4)
    dev_labels_en = ["dev50", "dev100", "dev200", "Full Dev"]
    dev_labels_zh = ["dev50", "dev100", "dev200", "完整开发集"]

    vote_lr = [85.35, 86.27, 87.00, 89.90]
    snk_lr = [85.08, 86.46, 86.16, 88.83]
    cov_acc = [89.45, 91.11, 90.91, 91.36]
    ds_base = 82.90
    metal_base = 81.93

    ax1.grid(True, axis="y", linestyle="--", linewidth=0.55, color="#CBD5E1", alpha=0.8, zorder=0)
    ax1.set_axisbelow(True)

    # Shaded baseline zone
    ax1.axhspan(79.5, ds_base, color="#F8FAFC", alpha=0.9, zorder=0)
    ax1.axhline(
        ds_base,
        linestyle=":",
        linewidth=1.4,
        color=C_AMBER,
        zorder=2,
        label="DataSculpt Base (Full Dev: 82.90%)" if lang == "en" else "DataSculpt Base（完整开发集 82.90%）",
    )
    ax1.axhline(
        metal_base,
        linestyle="--",
        linewidth=1.25,
        color=C_TEAL,
        zorder=2,
        label="LF+MeTaL (Full Dev: 81.93%)" if lang == "en" else "LF+MeTaL（完整开发集 81.93%）",
    )

    ax1.plot(
        x_dev,
        cov_acc,
        color=C_NAVY,
        linestyle="-.",
        linewidth=1.55,
        marker="^",
        markersize=6.2,
        zorder=4,
        label="Covered Weak-Label Acc." if lang == "en" else "已覆盖弱标签准确率",
    )
    ax1.plot(
        x_dev,
        vote_lr,
        color=C_RED,
        linestyle="-",
        linewidth=2.0,
        marker="o",
        markersize=6.5,
        zorder=5,
        label="ResCo-LF (Vote + LR, Macro-F1)" if lang == "en" else "ResCo-LF（简单投票 + LR）",
    )
    ax1.plot(
        x_dev,
        snk_lr,
        color=C_CORAL,
        linestyle="--",
        linewidth=1.55,
        marker="s",
        markersize=5.4,
        zorder=4,
        label="ResCo-LF (Snorkel + LR, Macro-F1)" if lang == "en" else "ResCo-LF（Snorkel + LR）",
    )

    # Value annotations (cleanly staggered to avoid collisions)
    for i, val in enumerate(cov_acc):
        ax1.text(i, val + 0.52, f"{val:.2f}", ha="center", va="bottom", fontsize=7.5, color=C_NAVY, fontweight="bold")
    vote_offsets = [0.55, -0.95, 0.52, 0.45]
    for i, (val, dy) in enumerate(zip(vote_lr, vote_offsets)):
        va = "bottom" if dy > 0 else "top"
        ax1.text(i, val + dy, f"{val:.2f}", ha="center", va=va, fontsize=7.6, color=C_RED, fontweight="bold")

    # Callout highlighting +2.45 pp at dev50 over full-dev baselines
    ax1.annotate(
        "",
        xy=(0.24, 85.30),
        xytext=(0.24, 82.95),
        arrowprops=dict(arrowstyle="<->", color=C_RED, lw=1.15, mutation_scale=9),
        zorder=5,
    )
    ax1.text(
        0.34,
        84.12,
        "+2.45 pp\nvs. full-dev" if lang == "en" else "+2.45 pp\n超全量基线",
        fontsize=7.1,
        fontweight="bold",
        color="#BE123C",
        ha="left",
        va="center",
        bbox=dict(boxstyle="round,pad=0.22", fc="#FFF1F2", ec="#E11D48", lw=0.65, alpha=0.95),
        linespacing=1.12,
        zorder=6,
    )

    ax1.set_xlim(-0.35, 3.38)
    ax1.set_ylim(79.6, 93.4)
    ax1.set_xticks(x_dev)
    ax1.set_xticklabels(dev_labels_en if lang == "en" else dev_labels_zh, fontsize=8.5)
    ax1.set_yticks([80, 82, 84, 86, 88, 90, 92])
    ax1.tick_params(axis="y", labelsize=8.5)
    ax1.set_xlabel("Labeled Development Set Size" if lang == "en" else "带标签开发集规模", fontsize=9.0, labelpad=4)
    ax1.set_ylabel("4-Task Avg. Score (%)" if lang == "en" else "四任务均值 (%)", fontsize=9.0, labelpad=4)
    ax1.legend(
        loc="lower right",
        fontsize=6.8,
        frameon=True,
        facecolor="white",
        edgecolor="#CBD5E1",
        framealpha=0.94,
        handlelength=2.1,
        labelspacing=0.28,
    )
    ax1.text(
        0.5,
        -0.20,
        "(a) Dev-Set Size Sensitivity (4-Round)" if lang == "en" else "(a) 开发集规模敏感性（4 轮预算）",
        transform=ax1.transAxes,
        ha="center",
        va="top",
        fontsize=9.2,
        fontweight="bold",
    )

    # =========================================================================
    # Panel (b): Perturbation Robustness on 100% Perturbed Slice (20% Level)
    # =========================================================================
    perts = ["typo", "symbol", "distractor", "truncate"]
    pert_labels_en = ["Typo", "Symbol", "Distractor", "Truncate"]
    pert_labels_zh = ["拼写错误", "符号插入", "前缀干扰", "尾部截断"]

    d_rules = [rob["rules"][f"{p}_20"]["perturbed_slice"]["delta_macro_f1"] * 100 for p in perts]
    d_lr = [rob["lr"][f"{p}_20"]["perturbed_slice"]["delta_macro_f1"] * 100 for p in perts]
    d_bert = [rob["bert"][f"{p}_20"]["perturbed_slice"]["delta_macro_f1"] * 100 for p in perts]

    x_p = np.arange(len(perts))
    w = 0.255

    ax2.grid(True, axis="y", linestyle="--", linewidth=0.55, color="#CBD5E1", alpha=0.8, zorder=0)
    ax2.set_axisbelow(True)
    ax2.axhline(0.0, color="#334155", linewidth=0.9, zorder=3)

    b1 = ax2.bar(
        x_p - w,
        d_rules,
        width=w,
        color=C_SLATE_BLUE,
        edgecolor="#3B6998",
        linewidth=0.75,
        zorder=4,
        label="ResCo-LF Rules (Vote)" if lang == "en" else "ResCo-LF 纯规则（简单投票）",
    )
    b2 = ax2.bar(
        x_p,
        d_lr,
        width=w,
        color=C_RED,
        edgecolor="#7B1D14",
        linewidth=0.75,
        zorder=4,
        label="ResCo-LF + LR",
    )
    b3 = ax2.bar(
        x_p + w,
        d_bert,
        width=w,
        color=C_NAVY,
        edgecolor="#0F294A",
        linewidth=0.75,
        zorder=4,
        label="ResCo-LF + BERT",
    )

    for bars, col in [(b1, "#2B547E"), (b2, C_RED), (b3, C_NAVY)]:
        for bar in bars:
            h = bar.get_height()
            ax2.text(
                bar.get_x() + bar.get_width() / 2.0,
                h - 0.55,
                f"{h:.2f}",
                ha="center",
                va="top",
                fontsize=6.7,
                fontweight="bold",
                color=col,
            )

    # Compact highlight box: fail-safe abstention property of Rules
    ax2.text(
        0.03,
        0.13,
        (
            "Fail-safe rules (Typo / Sym / Dist):\n"
            "Correct → Wrong ≤ 0.07%\n"
            "(mostly graceful abstention)"
            if lang == "en"
            else "纯规则安全弃权（拼写/符号/前缀）：\n"
            "正确→误标翻转 ≤ 0.07%\n"
            "（绝大多数温和转为弃权）"
        ),
        transform=ax2.transAxes,
        fontsize=7.2,
        color="#1E3A5F",
        ha="left",
        va="bottom",
        bbox=dict(boxstyle="round,pad=0.30", fc="#EFF6FF", ec="#3B82F6", lw=0.7, alpha=0.95),
        linespacing=1.22,
        zorder=6,
    )

    ax2.set_xlim(-0.52, 3.55)
    ax2.set_ylim(-25.8, 1.8)
    ax2.set_xticks(x_p)
    ax2.set_xticklabels(pert_labels_en if lang == "en" else pert_labels_zh, fontsize=8.5)
    ax2.set_yticks([0, -5, -10, -15, -20, -25])
    ax2.tick_params(axis="y", labelsize=8.5)
    ax2.set_xlabel("Perturbation Type" if lang == "en" else "输入文本扰动类型", fontsize=9.0, labelpad=4)
    ax2.set_ylabel("7-Task Avg. ΔMacro-F1 (pp)" if lang == "en" else "7 任务均值 ΔMacro-F1 (pp)", fontsize=9.0, labelpad=3)
    ax2.legend(
        loc="lower left",
        bbox_to_anchor=(0.01, 0.38),
        fontsize=7.3,
        frameon=True,
        facecolor="white",
        edgecolor="#CBD5E1",
        framealpha=0.95,
    )
    ax2.text(
        0.5,
        -0.20,
        "(b) Robustness on 100% Perturbed Slice" if lang == "en" else "(b) 100% 受扰动子集鲁棒性（20% 档位）",
        transform=ax2.transAxes,
        ha="center",
        va="top",
        fontsize=9.2,
        fontweight="bold",
    )

    fig.subplots_adjust(left=0.065, right=0.985, top=0.96, bottom=0.22)

    if lang == "en":
        fig.savefig(OUT_DIR / "fig_sensitivity_robustness.png", dpi=300, bbox_inches="tight", pad_inches=0.06)
        fig.savefig(OUT_DIR / "fig_sensitivity_robustness.pdf", bbox_inches="tight", pad_inches=0.06)
    else:
        fig.savefig(OUT_DIR / "fig_sensitivity_robustness_zh.png", dpi=300, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


if __name__ == "__main__":
    draw_fig7("en")
    draw_fig7("zh")
    print("Saved Figure 7 successfully.")
