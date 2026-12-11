# Appendices B–F: Extended Experimental Details and Full Results

> These appendices continue directly from **Appendix A (Implementation Details and Default Hyperparameters)** in [Methodology_ACL_en.md](Methodology_ACL_en.md), providing full dataset statistics, per-task breakdowns, cost tables, qualitative rule edits, and extended analysis results referenced in Section 5.

---

# Appendix B: Experimental Setup Details

## B.1 Dataset Statistics and Splits

Table B1 summarizes all seven text classification benchmarks. SMS and YouTube follow the standard WRENCH splits; IMDb, Yelp, and AGNews preserve their archived train/dev/test splits; EDOS uses the official SemEval-2023 Task 10 split with binary sexism labels; and YouTube Collusion Scam (YCS) treats each comment thread (top-level comment plus replies) as one instance with disjoint videos across train, dev, and test splits. Unlabeled training labels are never accessed during optimization; $\mathcal{D}_v$ is used strictly for feedback construction, subset selection, class-prior estimation, and downstream model selection; and $\mathcal{D}_{te}$ is reserved solely for final evaluation.

**Table B1: Statistics of the seven benchmark datasets.**

| Dataset | Task | Classes | #Class ($K$) | Unlabeled Train $\|\mathcal{D}_u\|$ | Dev $\|\mathcal{D}_v\|$ | Test $\|\mathcal{D}_{te}\|$ |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| SMS | SMS spam detection | ham, spam | 2 | 4,571 | 500 | 500 |
| YouTube | Comment spam detection | ham, spam | 2 | 1,686 | 120 | 250 |
| IMDb | Movie review sentiment | neg, pos | 2 | 20,000 | 2,500 | 2,500 |
| Yelp | Business review sentiment | neg, pos | 2 | 30,400 | 3,800 | 3,800 |
| AGNews | News topic classification | World, Sports, Biz, Tech | 4 | 96,000 | 12,000 | 12,000 |
| EDOS | Online sexism detection (imbalanced) | non-sexist, sexist | 2 | 14,000 | 2,000 | 4,000 |
| YCS | Collusion scam thread detection | benign, collusion scam | 2 | 1,256 | 308 | 639 |
| **Total** | — | — | — | **167,913** | **21,228** | **23,689** |

## B.2 Baselines, Downstream Training, and Cost Accounting

- **Base LLM and Iteration Budgets.** Both the Generation Agent and Refinement Agent invoke DeepSeek V4 Pro at temperature $0.1$. Main runs (§5.2–§5.3) iterate from handcrafted initial LFs ($v_1$) until validation net labeling utility $Q$ nears saturation or early stopping triggers, totaling `7, 4, 4, 6, 6, 9, 6` attempts across SMS, YouTube, IMDb, Yelp, AGNews, EDOS, and YCS (with IMDb round 4 $v_5$ and EDOS round 5 $v_6$ rejected), retaining versions `v8, v5, v4, v7, v7, v10, v7`. All controlled ablations (§5.4) and dev-set sensitivity runs (§5.5) use a uniform 4-round attempt budget ($T_{\mathrm{abl}}=4$; retained main versions `v5, v5, v4, v5, v5, v5, v5`).
- **Downstream Classifiers.**
  - **TF-IDF + Logistic Regression (LR):** Word 1–2 grams (`max_features=100,000`, sublinear TF) trained on non-abstain weak training labels (`liblinear` for binary, `lbfgs` for multi-class, `max_iter=2000`, seed 42), selecting $C \in \{0.1, 1.0, 10.0\}$ on $\mathcal{D}_v$ (positive-class F1 for binary, Macro-F1 for multi-class).
  - **BERT Fine-Tuning:** `bert-base-cased` fine-tuned for 3 epochs (`lr=2e-5`, weight decay `0.01`, warmup ratio `0.1`), selecting the best dev checkpoint. Maximum sequence length is `128` (`longest_first`) for SMS, YouTube, AGNews, and EDOS; `256` (`longest_first`) for IMDb and Yelp; and `512` (`head_tail` truncation preserving thread head and closing replies) for YCS.
- **Cost Accounting.** For ResCo-LF, tokens and runtime include all valid attempted rounds from $v_1$ (including rejected proposals and initial evaluation, excluding failed-API retry backoff and continuation re-evaluation). Direct LLM costs (DeepSeek 0-shot/3-shot) reflect test-set-only per-instance inference.

---

# Appendix C: Extended Main Results

## C.1 Downstream Classification Accuracy (Companion to Table 1)

**Table C1: Full test-set downstream Accuracy (%) across seven benchmarks.** Direct LLM inference is shown as reference; best results among weak-supervision methods are in **bold**.

| Method | SMS | YouTube | IMDb | Yelp | AGNews | EDOS | YCS | **Avg. Acc.** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Direct LLM Inference (Reference)* | | | | | | | | |
| DeepSeek 0-shot | 96.40 | 91.60 | 94.44 | 98.50 | 88.14 | 70.43 | 98.28 | 91.11 |
| DeepSeek 3-shot | 98.00 | 88.40 | 94.16 | 98.58 | 87.73 | 68.13 | 97.65 | 90.38 |
| *Weak Supervision Baselines* | | | | | | | | |
| LF + MeTaL + BERT/LR | 93.60 | 87.60 | 76.55 | 84.08 | 83.51 | 73.43 | 94.84 | 84.80 |
| DataSculpt Base | 96.60 | 77.92 | 79.30 | 84.98 | 75.30 | 73.10 | 88.11 | 82.19 |
| *ResCo-LF (Ours)* | | | | | | | | |
| Snorkel + LR | 97.80 | 91.60 | 85.32 | 86.45 | 84.97 | 62.55 | **97.34** | 86.58 |
| Simple Vote + LR | 98.40 | 93.20 | **86.32** | **91.18** | 85.37 | 79.35 | 96.71 | **90.08** |
| Snorkel + BERT | **99.00** | **95.60** | 83.16 | 87.97 | **85.83** | 59.27 | **97.34** | 86.88 |
| Simple Vote + BERT | 98.80 | 95.20 | 83.80 | 89.39 | 85.64 | **79.72** | 95.93 | 89.78 |

## C.2 Detailed Weak-Label Quality Breakdown (Companion to Table 2)

**Table C2: Per-dataset test-set weak-label coverage, conflict rate, Full F1/Accuracy, and covered accuracy (%).**

| Method | Metric | SMS | YouTube | IMDb | Yelp | AGNews | EDOS | YCS | **Avg.** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Fixed Benchmark LFs (Reference)* | | | | | | | | | |
| Fixed LFs + Snorkel | Cov. / Conf. | 82.00 / 6.40 | 73.20 / 17.20 | 54.16 / 5.72 | 70.13 / 11.45 | 66.65 / 7.90 | 20.13 / 0.03 | 56.18 / 6.26 | 60.35 / 7.85 |
| | Full F1 / Full Acc | 40.86 / 68.40 | 63.91 / 54.40 | 53.49 / 43.04 | 63.90 / 55.55 | 64.82 / 54.33 | 14.62 / 13.93 | 64.00 / 50.39 | 52.23 / 48.58 |
| *Same-Start Optimization (from $v_1$)* | | | | | | | | | |
| Initial LFs ($v_1$) + Vote | Out. Cov. / Conf. | 6.20 / 0.00 | 30.40 / 0.00 | 14.76 / 0.28 | 20.87 / 0.32 | 27.47 / 0.77 | 1.75 / 0.03 | 26.13 / 0.00 | 18.23 / 0.20 |
| | Full F1 / Full Acc | 26.26 / 6.00 | 42.86 / 28.00 | 22.72 / 13.04 | 30.51 / 19.03 | 36.61 / 23.67 | 4.61 / 1.47 | 37.87 / 24.10 | 28.78 / 16.47 |
| | Covered Acc. | 96.77 | 92.11 | 88.35 | 91.17 | 86.17 | 84.29 | 92.22 | 90.15 |
| RuleCleaner + Snorkel | Cov. / Conf. | 98.60 / 46.80 | 82.80 / 57.60 | 100.00 / 93.28 | 99.95 / 66.13 | 100.00 / 98.08 | 99.55 / 76.33 | 100.00 / 64.95 | 97.27 / 71.88 |
| | Full F1 / Full Acc | 71.59 / 80.40 | 56.30 / 51.60 | 55.26 / 55.28 | 55.07 / 55.11 | 34.69 / 35.28 | **55.11 / 59.18** | **86.21 / 86.23** | 59.18 / 60.44 |
| ResCo-LF + Snorkel | Out. Cov. / Conf. | 83.20 / 1.20 | 75.60 / 0.80 | 75.52 / 10.04 | 76.39 / 10.34 | 54.73 / 4.98 | 46.42 / 0.78 | 72.93 / 2.35 | 69.26 / 4.36 |
| | Full F1 / Full Acc | 87.52 / 81.40 | 78.06 / 69.20 | **72.32 / 63.68** | 73.01 / 65.47 | **62.15 / 48.20** | 44.62 / 35.73 | 82.04 / 70.58 | 71.39 / 62.04 |
| | Covered Acc. | 97.84 | 91.53 | 84.32 | 85.70 | 88.06 | 76.95 | 96.78 | 88.74 |
| ResCo-LF + Vote | Out. Cov. / Conf. | 83.00 / 1.20 | 74.80 / 0.80 | 71.16 / 10.04 | 72.97 / 10.34 | 52.45 / 4.98 | 45.85 / 0.78 | 71.36 / 2.35 | 67.37 / 4.36 |
| | Full F1 / Full Acc | **88.64 / 81.80** | **82.88 / 72.80** | 71.75 / 61.52 | **75.65 / 66.21** | 62.00 / 47.34 | 48.53 / 40.73 | 81.10 / 69.17 | **72.94 / 62.80** |
| | Covered Acc. | 98.55 | 97.33 | 86.45 | 90.73 | 90.26 | 88.82 | 96.93 | **92.72** |

---

# Appendix D: Per-Dataset Efficiency and Cost Breakdown (Companion to Figure 5)

**Table D1: Per-dataset runtime (s) and cumulative LLM token usage across all methods.** ResCo-LF includes all valid attempts (including rejected rounds); DeepSeek 0-shot/3-shot reflect test-set-only inference. `†` denotes 6-task total/average excluding unlogged AGNews 3-shot wall-clock time.

| Method | Metric | SMS | YouTube | IMDb | Yelp | AGNews | EDOS | YCS | **Total / Avg.** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Fixed LFs + Snorkel | Time (s) | 1.7 | 2.1 | 3.1 | 3.3 | 83.9 | 7.0 | 1.5 | 102.5 / 14.6 |
| RuleCleaner | Time (s) | 7.8 | 23.5 | 28.0 | 26.1 | 186.5 | 67.0 | 78.7 | 417.6 / 59.7 |
| LF + MeTaL + BERT/LR | Time (s) | 14.2 | 7.8 | 147.4 | 261.8 | 1,308.8 | 170.6 | 43.6 | 1,954.0 / 279.1 |
| DataSculpt Base | Time (s) | 189.7 | 159.5 | 734.1 | 1,232.6 | 2,141.3 | 227.8 | 220.3 | 4,905.3 / 700.8 |
| | Tokens | 89.3k | 70.5k | 175.8k | 237.0k | 140.5k | 69.2k | 94.8k | 877.1k / 125.3k |
| DeepSeek 0-shot *(test only)* | Time (s) | 253.9 | 118.7 | 1,010.6 | 1,668.3 | 5,563.4 | 1,681.6 | 366.6 | 10,663.1 / 1,523.3 |
| | Tokens | 37.4k | 21.9k | 773.4k | 826.6k | 1,297.4k | 489.3k | 372.3k | 3,818.2k / 545.5k |
| DeepSeek 3-shot *(test only)* | Time (s) | 204.0 | 103.8 | 1,452.0 | 1,661.8 | — | 1,993.8 | 469.9 | 5,885.4 / 980.9† |
| | Tokens | 91.7k | 38.6k | 2,628.8k | 2,201.2k | 2,941.6k | 909.3k | 1,773.6k | 10,584.9k / 1,512.1k |
| **ResCo-LF (4-round)** | Attempts (Acc.) | 4 (4) | 4 (4) | 4 (3) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 28 (27) / 4.0 (3.9) |
| | Time (s) | 263.7 | 251.5 | 1,626.1 | 813.3 | 578.0 | 331.4 | 241.9 | 4,105.9 / 586.6 |
| | Tokens | 64.3k | 69.8k | 135.6k | 104.4k | 125.7k | 114.1k | 108.6k | 722.4k / 103.2k |
| **ResCo-LF (Full)** | Attempts (Acc.) | 7 (7) | 4 (4) | 4 (3) | 6 (6) | 6 (6) | 9 (8) | 6 (6) | 42 (40) / 6.0 (5.7) |
| | Time (s) | 482.2 | 251.5 | 1,626.1 | 1,310.4 | 885.2 | 1,036.9 | 437.8 | 6,030.0 / 861.4 |
| | Tokens | 115.2k | 69.8k | 135.6k | 186.9k | 185.3k | 334.0k | 163.2k | 1,190.0k / 170.0k |

---

# Appendix E: Extended Ablations and Qualitative Rule Edits (Companion to Table 3 & Figure 6)

## E.1 Complete Per-Task Ablation Breakdown

**Table E1: Full per-task ablation metrics under the uniform 4-round attempt budget (Simple Vote + TF-IDF+LR).**

| Metric | Variant | SMS | YouTube | IMDb | Yelp | AGNews | EDOS | YCS | **Avg.** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LR Accuracy (%)** | **ResCo-LF (Full, 4r)** | 98.40 | 93.20 | **86.32** | **91.55** | **85.38** | 74.75 | 95.31 | **89.27** |
| | w/o Dual-Agent | 98.20 | 92.40 | 84.16 | 85.18 | 84.03 | **80.33** | **97.34** | 88.80 |
| | w/o Residual | 98.40 | **94.00** | 85.12 | 89.11 | 84.44 | 58.23 | 94.52 | 86.26 |
| | w/o Set-Level | **99.00** | 92.00 | 84.72 | 87.39 | 84.71 | 76.78 | 96.09 | 88.67 |
| **LF Coverage (%)** | **ResCo-LF (Full, 4r)** | 73.00 | **75.60** | **75.52** | **69.58** | 49.47 | 25.00 | 70.74 | 62.70 |
| | w/o Dual-Agent | 58.80 | 75.20 | 52.60 | 66.79 | **60.72** | **57.27** | 74.18 | **63.65** |
| | w/o Residual | 77.60 | 72.00 | 49.72 | 69.34 | 60.33 | 17.22 | **85.76** | 61.71 |
| | w/o Set-Level | **81.20** | 61.20 | 57.36 | 61.87 | 48.65 | 28.73 | 61.19 | 57.17 |
| **Weak Full F1 (%)** | **ResCo-LF (Full, 4r)** | 84.60 | 82.88 | **71.75** | **71.74** | 57.38 | 28.23 | 77.19 | 67.68 |
| | w/o Dual-Agent | 77.85 | **83.03** | 60.04 | 68.18 | **64.83** | **51.27** | 80.39 | **69.37** |
| | w/o Residual | 88.21 | 82.00 | 58.03 | 70.71 | 64.72 | 29.33 | **86.65** | 68.52 |
| | w/o Set-Level | **89.97** | 71.68 | 63.63 | 68.25 | 58.19 | 35.30 | 72.19 | 65.60 |
| **Accepted Rounds** | **ResCo-LF (Full, 4r)** | 4 | 4 | 3 | 4 | 4 | 4 | 4 | **3.86** |
| | w/o Dual-Agent | 4 | 4 | 4 | 3 | 4 | 4 | 4 | **3.86** |
| | w/o Residual | 3 | 4 | 3 | 4 | 4 | 3 | 4 | 3.57 |
| | w/o Set-Level | 4 | 3 | 4 | 3 | 4 | 4 | 4 | 3.71 |
| **Total Tokens** | **ResCo-LF (Full, 4r)** | 64.3k | 69.8k | 135.6k | **104.4k** | 125.7k | 114.1k | 108.6k | 103.2k |
| | w/o Dual-Agent | 67.0k | 59.6k | 128.7k | 128.6k | 152.6k | **91.7k** | 140.8k | 109.9k |
| | w/o Residual | 60.9k | 62.6k | **122.3k** | 133.5k | **113.0k** | 106.9k | 105.3k | **100.6k** |
| | w/o Set-Level | **54.1k** | **49.2k** | 141.4k | 158.5k | 124.8k | 122.7k | **104.1k** | 107.8k |
| **Total Runtime (s)** | **ResCo-LF (Full, 4r)** | 263.7 | 251.5 | 1,626.1 | 813.3 | **578.0** | 331.4 | 241.9 | 586.6 |
| | w/o Dual-Agent | 173.3 | 157.4 | 1,156.3 | 664.2 | 609.6 | 274.3 | 405.4 | 491.5 |
| | w/o Residual | 217.5 | 181.1 | **689.9** | 694.8 | 968.4 | **271.3** | **235.4** | **465.5** |
| | w/o Set-Level | **137.4** | **127.5** | 1,207.9 | **662.3** | 794.7 | 299.3 | 256.6 | 498.0 |

*(Note: Full 4-round runtime on IMDb includes 879.0s of local set-level evaluation on the rejected round-4 candidate $v_5$.)*

## E.2 Qualitative Case Study of Rule Edits (YouTube $v_2 \to v_3$ Running Example)

Continuing the YouTube $v_2 \to v_3$ trace from Figures 2–4 in Section 4, we show two actual executable Python edits produced in parallel by the Refinement and Generation Agents and selected by set-level optimization.

**1. Targeted Boundary Tightening by Refinement Agent (`modify`: `lf_video_opinion`).**
In $v_2$, `lf_video_opinion` achieved 94.4% dev precision but falsely voted `HAM` on engagement-bait spam and caused unlabeled ties (Figure 2, right). The Refinement Agent preserved its core opinion pattern while adding generalizable `sub me` and engagement-bait exclusion guards (without hardcoding specific error texts):

```python
# Before (v2): lf_video_opinion
def lf_video_opinion(text):
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    opinion = r"\b(?:love|like|hate|great|amazing|beautiful|awesome|best|worst|boring)\b"
    subject = r"\b(?:song|music|video|voice|dance|performance|singer|beat|lyrics)\b"
    if re.search(opinion, text) and re.search(subject, text):
        return HAM
    return ABSTAIN

# After (v3): added generalizable sub-for-sub and engagement-bait guards
def lf_video_opinion(text):
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|sub\s+me|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:like|share|comment)\s+(?:this|my|the)\s+comment\b|\bcomment\s+(?:if|below|down)\b", text):
        return ABSTAIN
    opinion = r"\b(?:love|like|hate|great|amazing|beautiful|awesome|best|worst|boring)\b"
    subject = r"\b(?:song|music|video|voice|dance|performance|singer|beat|lyrics)\b"
    if re.search(opinion, text) and re.search(subject, text):
        return HAM
    return ABSTAIN
```

**2. Residual-Driven Rule Discovery by Generation Agent (`add`: `lf_nostalgia_time_reflection_ham`).**
Guided by the uncovered nostalgia cluster in Figure 2 (*"I felt old when I realized this song was 5 years old..."*), the Generation Agent avoided flagged dev-specific caution terms (`shakira`, `waka waka`) and synthesized a reusable temporal-reflection rule with explicit promotional exclusions:

```python
# Added in v3 by Generation Agent
def lf_nostalgia_time_reflection_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\b(?:subscribe|follow|check out|channel|page|promo|link|free|money|giveaway|support my)\b)', t):
        return -1
    time_terms = re.findall(r'\b(?:years?|year|ago|old|remember|memories|memory|nostalgia|nostalgic|childhood|time flies|back in|when i was|felt old|realized|realise|soon|already|decade)\b', t)
    media_terms = re.findall(r'\b(?:song|music|video|track|album|heard|listen|listening|voice|performance|dance|lyrics)\b', t)
    if len(time_terms) >= 1 and len(media_terms) >= 1:
        return 0
    if len(time_terms) >= 2 and len(re.findall(r'\w+', t)) <= 10:
        return 0
    return -1
```

---

# Appendix F: Extended Sensitivity, Robustness, and Transfer Results (Companion to Section 5.5)

## F.1 Full Dev-Set Size Sensitivity Breakdown (Companion to Figure 7a)

**Table F1: Per-task test metrics across stratified nested development sets (uniform 4-round budget, %).**

| Dev Size | Metric | SMS | Yelp | AGNews | IMDb | **4-Task Avg.** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **dev50** | LF Cov. / Cov. Acc. | 75.40 / 96.77 | 67.89 / 89.84 | 49.72 / 86.96 | 70.28 / 84.23 | 65.82 / 89.45 |
| | Accepted Rounds | 4 | 3 | 4 | 4 | 3.75 |
| | Simple Vote + LR (F1 / Acc) | 90.67 / 96.20 | 84.01 / 84.55 | 81.32 / 81.55 | 85.40 / 85.40 | 85.35 / 86.93 |
| | Snorkel + LR (F1 / Acc) | 88.35 / 95.40 | 86.23 / 86.61 | 80.50 / 80.67 | 85.23 / 85.24 | 85.08 / 86.98 |
| **dev100** | LF Cov. / Cov. Acc. | 65.80 / 98.47 | 73.47 / 89.62 | 54.49 / 89.34 | 63.40 / 86.99 | 64.29 / 91.11 |
| | Accepted Rounds | 4 | 4 | 4 | 3 | 3.75 |
| | Simple Vote + LR (F1 / Acc) | 92.31 / 96.80 | 88.21 / 88.42 | 81.97 / 82.27 | 82.58 / 82.88 | 86.27 / 87.59 |
| | Snorkel + LR (F1 / Acc) | 91.22 / 96.40 | 90.00 / 90.16 | 82.88 / 83.14 | 81.72 / 82.04 | 86.46 / 87.94 |
| **dev200** | LF Cov. / Cov. Acc. | 65.20 / 98.12 | 74.26 / 91.81 | 44.35 / 89.01 | 73.36 / 84.68 | 64.29 / 90.91 |
| | Accepted Rounds | 4 | 4 | 4 | 4 | 4.00 |
| | Simple Vote + LR (F1 / Acc) | 93.56 / 97.20 | 90.47 / 90.58 | 83.99 / 83.92 | 79.98 / 80.52 | 87.00 / 88.06 |
| | Snorkel + LR (F1 / Acc) | 91.35 / 96.40 | 91.73 / 91.79 | 80.59 / 80.88 | 80.97 / 81.36 | 86.16 / 87.61 |
| **Full Dev** | LF Cov. / Cov. Acc. | 73.00 / 98.63 | 69.58 / 90.82 | 49.47 / 89.56 | 75.52 / 86.45 | 66.89 / 91.36 |
| | Accepted Rounds | 4 | 4 | 4 | 3 | 3.75 |
| | Simple Vote + LR (F1 / Acc) | 96.37 / 98.40 | 91.47 / 91.55 | 85.44 / 85.38 | 86.31 / 86.32 | **89.90 / 90.41** |
| | Snorkel + LR (F1 / Acc) | 96.37 / 98.40 | 88.51 / 88.71 | 85.17 / 85.08 | 85.26 / 85.32 | 88.83 / 89.38 |

## F.2 Full Perturbation Robustness Breakdown (Companion to Table 5 & Figure 7b)

**Table F2a: 7-task average robustness on full test sets (10%/20% noise) and on the 100% perturbed slice (20% level, %).**

| Scope / Condition | Rules (Vote) F1 (Δ) | +LR F1 (Δ) | +BERT F1 (Δ) | Rules Cov. (Δ) | Rules Cov.Acc (Δ) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| *Full Test Set (10% / 20% Corpus Noise)* | | | | | |
| Clean | 72.94 | 87.41 | 88.51 | 67.37 | 92.73 |
| Typo (10% / 20%) | 72.62 (−0.32) / 72.37 (−0.57) | 87.37 (−0.05) / 87.26 (−0.15) | 88.49 (−0.03) / 88.45 (−0.06) | 67.02 / 66.64 | 92.61 / 92.63 |
| Symbol (10% / 20%) | 72.66 (−0.28) / 72.60 (−0.34) | 87.42 (+0.01) / 87.40 (−0.02) | 88.46 (−0.05) / 88.43 (−0.08) | 66.98 / 66.90 | 92.70 / 92.66 |
| Distractor (10% / 20%) | 72.60 (−0.34) / 72.53 (−0.41) | 86.91 (−0.50) / 86.52 (−0.89) | 87.68 (−0.84) / 87.34 (−1.17) | 66.75 / 66.60 | 92.72 / 92.74 |
| Truncate (10% / 20%) | 71.07 (−1.87) / 69.23 (−3.71) | 86.68 (−0.74) / 86.08 (−1.33) | 87.51 (−1.00) / 86.62 (−1.89) | 65.45 / 63.75 | 92.43 / 92.01 |

| 100% Perturbed Slice (20% Level) | Rules ΔF1 / Flip% | +LR ΔF1 / Flip% | +BERT ΔF1 / Flip% | Rules Safe-Abstain% | Rules Correct→Wrong% |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Typo | −3.04 / 5.44% | −0.74 / 1.21% | −0.30 / 1.67% | 4.53% | **0.01%** |
| Symbol | −1.90 / 3.64% | −0.09 / 0.88% | −0.41 / 1.03% | 2.96% | **0.07%** |
| Distractor | −3.27 / 9.24% | −4.72 / 6.18% | −5.39 / 8.32% | 6.53% | **0.03%** |
| Truncate | −22.02 / 34.21% | −6.90 / 8.88% | −10.37 / 13.66% | 25.14% | 1.59% |

**Table F2b: Per-task full test Macro-F1 (%) across all nine perturbation conditions and three ResCo-LF layers.**

| Layer | Task | Clean | Typo (10 / 20) | Symbol (10 / 20) | Distractor (10 / 20) | Truncate (10 / 20) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Rules (Vote)** | SMS | 88.64 | 88.57 / 88.50 | 88.64 / 88.50 | 88.50 / 88.57 | 85.87 / 82.60 |
| | YouTube | 82.88 | 81.12 / 79.67 | 81.30 / 81.30 | 80.18 / 78.87 | 80.78 / 79.07 |
| | IMDb | 71.75 | 71.75 / 71.78 | 71.71 / 71.72 | 71.79 / 71.95 | 69.73 / 67.68 |
| | Yelp | 75.65 | 75.47 / 75.38 | 75.49 / 75.40 | 75.72 / 75.85 | 73.96 / 72.22 |
| | AGNews | 62.00 | 61.85 / 61.66 | 61.88 / 61.74 | 62.39 / 62.84 | 60.33 / 58.49 |
| | EDOS | 48.53 | 48.49 / 48.48 | 48.52 / 48.42 | 48.52 / 48.52 | 47.52 / 47.35 |
| | YCS | 81.10 | 81.10 / 81.10 | 81.10 / 81.10 | 81.10 / 81.10 | 79.29 / 77.18 |
| **+LR** | SMS | 96.37 | 96.37 / 96.37 | 96.37 / 96.37 | 96.37 / 96.37 | 95.40 / 94.40 |
| | YouTube | 93.09 | 93.09 / 92.69 | 93.09 / 93.09 | 91.85 / 91.43 | 92.68 / 92.27 |
| | IMDb | 86.31 | 86.35 / 86.27 | 86.27 / 86.23 | 86.31 / 86.31 | 85.51 / 84.90 |
| | Yelp | 91.09 | 90.99 / 90.93 | 91.12 / 91.09 | 90.60 / 90.44 | 90.61 / 89.69 |
| | AGNews | 85.41 | 85.39 / 85.30 | 85.37 / 85.34 | 84.38 / 83.42 | 84.79 / 84.36 |
| | EDOS | 62.98 | 62.73 / 62.64 | 63.09 / 63.00 | 62.23 / 61.19 | 61.76 / 61.28 |
| | YCS | 96.64 | 96.64 / 96.64 | 96.64 / 96.64 | 96.64 / 96.48 | 96.00 / 95.68 |
| **+BERT** | SMS | 97.31 | 97.31 / 97.31 | 97.31 / 97.31 | 94.04 / 92.90 | 95.89 / 93.89 |
| | YouTube | 95.15 | 94.74 / 94.74 | 94.74 / 94.74 | 92.36 / 91.16 | 93.51 / 91.45 |
| | IMDb | 83.80 | 83.88 / 83.80 | 83.92 / 83.92 | 83.72 / 83.92 | 83.20 / 82.80 |
| | Yelp | 89.27 | 89.30 / 89.29 | 89.24 / 89.24 | 89.46 / 89.57 | 88.89 / 88.24 |
| | AGNews | 85.77 | 85.79 / 85.74 | 85.77 / 85.73 | 85.70 / 85.70 | 85.38 / 85.07 |
| | EDOS | 72.45 | 72.56 / 72.44 | 72.40 / 72.39 | 72.62 / 72.61 | 71.38 / 70.85 |
| | YCS | 95.84 | 95.84 / 95.84 | 95.84 / 95.67 | 95.84 / 95.51 | 94.37 / 94.04 |

## F.3 Complete Cross-Source Script Transfer Results (Companion to Table 4)

**Table F3: Full bidirectional zero-shot transfer results between SMS and YouTube spam detection and per-LF migration status counts (%).**

| Direction | Aggregator | Script Source | LF Cov. | Out. Cov. / Conf. | Weak Full F1 / Acc | Cov. Acc. | LR F1 / Acc | LF Status (Good / Mid / Dormant / Mismatch) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **SMS → YouTube** | Simple Vote | Transferred (`SMS v8`, 34 LFs) | 52.80 | 52.80 / 0.40 | 29.74 / 30.80 | 58.33 | 39.08 / 54.80 | 5 / 11 / 10 / **8** |
| | Simple Vote | In-domain (`YouTube v5`, 20 LFs) | 75.60 | 74.80 / 0.80 | 82.88 / 72.80 | 97.33 | 93.09 / 93.20 | — |
| | Snorkel | Transferred (`SMS v8`, 34 LFs) | 52.80 | 52.80 / 0.40 | 29.52 / 29.60 | 56.06 | 39.52 / 54.40 | 5 / 11 / 10 / **8** |
| | Snorkel | In-domain (`YouTube v5`, 20 LFs) | 75.60 | 75.60 / 0.80 | 78.06 / 69.20 | 91.53 | 91.43 / 91.60 | — |
| **YouTube → SMS** | Simple Vote | Transferred (`YouTube v5`, 20 LFs) | 11.40 | 11.40 / 0.00 | 20.09 / 10.80 | **94.74** | **78.11 / 92.40** | 5 / 7 / 8 / **0** |
| | Simple Vote | In-domain (`SMS v8`, 34 LFs) | 83.20 | 83.00 / 1.20 | 88.64 / 81.80 | 98.55 | 96.37 / 98.40 | — |
| | Snorkel | Transferred (`YouTube v5`, 20 LFs) | 11.40 | 11.40 / 0.00 | 9.59 / 9.40 | 82.46 | 46.41 / 86.60 | 5 / 7 / 8 / **0** |
| | Snorkel | In-domain (`SMS v8`, 34 LFs) | 83.20 | 83.20 / 1.20 | 87.52 / 81.40 | 97.84 | 94.90 / 97.80 | — |
