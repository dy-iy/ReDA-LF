# 3 Preliminaries

**Programmatic Weak Supervision and Voting Matrix.** Let $\mathcal{D}_u = \{x_i\}_{i=1}^{N}$ be an unlabeled training set, $\mathcal{D}_v = \{(x_i, y_i)\}_{i=1}^{M}$ a small labeled development set ($M \ll N$) with $x_i \in \mathcal{X}$ and $y_i \in \mathcal{Y} = \{0, 1, \ldots, K-1\}$, and $\mathcal{D}_{te}$ a held-out test set. Ground-truth labels on $\mathcal{D}_u$ are never observed, and $\mathcal{D}_{te}$ is used solely for final evaluation.

A **Labeling Function (LF)** $\lambda : \mathcal{X} \to \mathcal{Y} \cup \{-1\}$ is an executable rule (e.g., keyword patterns, scoring logic, or structural checks) that assigns a class label to an input text or returns $-1$ to abstain. Applying an LF set $\Lambda = \{\lambda_1, \ldots, \lambda_m\}$ to a dataset $\mathcal{D}$ yields a voting matrix $L_{\mathcal{D}}(\Lambda)$ with entries $L_{\mathcal{D}}(\Lambda)[i, j] = \lambda_j(x_i)$. A sample is *covered* if at least one LF outputs a non-abstain label, and *conflicting* if non-abstain votes disagree across classes. The **Voting Conflict Rate** on $\mathcal{D}$ is:

$$
\operatorname{Conflict}(\Lambda, \mathcal{D}) = \frac{1}{|\mathcal{D}|} \sum_{i=1}^{|\mathcal{D}|} \mathbf{1}\!\left[\left|\{L_{\mathcal{D}}(\Lambda)[i, j] \mid L_{\mathcal{D}}(\Lambda)[i, j] \neq -1\}\right| > 1\right]. \tag{1}
$$

An aggregator combines each row of $L_{\mathcal{D}}(\Lambda)$ into a weak label $\hat{y}_i(\Lambda) \in \mathcal{Y} \cup \{-1\}$. Simple majority voting ignores abstentions and outputs the unique plurality class (abstaining on zero votes or ties), while label models such as Snorkel estimate LF accuracies from voting patterns. An LF's impact on the final weak label depends on how it interacts with other LFs: in binary classification, $(1, 0, -1)$ and $(1, 1, 0)$ are both covered and conflicting, yet majority voting abstains on the former due to a tie while outputting class $1$ on the latter. Non-abstain weak labels on $\mathcal{D}_u$ train downstream classifiers evaluated on $\mathcal{D}_{te}$.

**Problem Formulation.** Given an initial LF set $\Lambda^{(0)}$, $\mathcal{D}_u$, and $\mathcal{D}_v$, we aim to iteratively refine $\Lambda^{(t)}$ within a per-round edit budget $B$ to improve weak-label quality and downstream performance. Rather than rewriting the entire script each round, updates are represented as edit operations $o = (a_o, n_o, f_o)$, where $a_o \in \{\mathrm{add}, \mathrm{modify}, \mathrm{delete}\}$ is the edit type, $n_o$ is the target LF name, and $f_o$ is executable Python code ($f_o = \varnothing$ for `delete`). Let $\Lambda \oplus \mathcal{O}$ denote applying a set of edits $\mathcal{O}$ with distinct target LFs ($|\mathcal{O}| \le B$) to $\Lambda$.

On $\mathcal{D}_v$, we evaluate $\Lambda$ under simple majority voting using **Class-Balanced Net Labeling Utility**:

$$
Q(\Lambda) = \frac{1}{K} \sum_{k=0}^{K-1} u_k(\Lambda), \qquad
u_k(\Lambda) = \frac{C_k(\Lambda) - \alpha W_k(\Lambda)}{M_k}, \tag{2}
$$

where $C_k(\Lambda)$, $W_k(\Lambda)$, and $A_k(\Lambda)$ count correctly predicted, mislabeled, and abstained dev examples of true class $k$ ($M_k = C_k + W_k + A_k$), with $\alpha = 1$ by default. Per-class net labeling utility $u_k(\Lambda) \in [-\alpha, 1]$ rewards correct labels ($+1$), treats abstention neutrally ($0$), and penalizes errors ($-\alpha$), while macro-averaging prevents majority classes from dominating optimization. We also track per-class recall $R_k(\Lambda) = C_k(\Lambda) / M_k$.

---

# 4 Methodology

**Overview.** We propose **ResCo-LF**, an iterative framework that optimizes an LF set according to each edit's marginal effect on aggregate votes. Figure 1 summarizes one iteration (detailed in Algorithm 1), comprising three steps:

1. *Residual and error diagnosis (§4.1).* From current voting results on $\mathcal{D}_v$ and $\mathcal{D}_u$, the system builds two separate summaries: **coverage gap** feedback ($\mathcal{F}_{\mathrm{gen}}$) and faulty-LF feedback ($\mathcal{F}_{\mathrm{ref}}$).
2. *Parallel rule generation and refinement (§4.2).* A generation agent and a refinement agent run in parallel on $\mathcal{F}_{\mathrm{gen}}$ and $\mathcal{F}_{\mathrm{ref}}$, directly emitting executable edits into a candidate pool $\mathcal{P}$.
3. *Set-level selection and update acceptance (§4.3).* After filtering, up to $B$ edits are chosen via greedy selection and backward pruning, and accepted only if $Q$ improves by at least $\epsilon$.

Within a single iteration $t$, we omit the superscript $(t)$ where unambiguous.

![Framework overview of ResCo-LF](图片和附件/image.png)

### Algorithm 1: ResCo-LF

![Algorithm 1: ResCo-LF Iterative Optimization](图片和附件/algorithm1_en.png)

## 4.1 Residual and Error Diagnosis

Passing full texts and all existing LF code directly into an LLM is costly, distracts the model, and overlooks minority classes. Before calling the LLM, ResCo-LF builds two compact summaries from current voting matrices on $\mathcal{D}_v$ and $\mathcal{D}_u$.

**Coverage Gap Feedback ($\mathcal{F}_{\mathrm{gen}}$).** $\mathcal{F}_{\mathrm{gen}}$ omits existing LF source code and provides four compact inputs:

- *Priority classes and LF summary.* Classes are sorted ascending by per-class net labeling utility $u_k$ (tie-breaking by recall $R_k$). Classes with $u_k < \tau_u$ form the priority set $\mathcal{Y}_{\mathrm{pri}}$ (defaulting to the lowest-ranked class if all meet $\tau_u$), paired with per-class $(C_k, W_k, A_k)$ counts and a compact statistics table of existing LFs to avoid duplicate rules.
- *Class-stratified residual clustering.* We extract per-class dev abstention **residual samples** (zero votes or ties) and unlabeled residual samples not triggered by any LF:

  $$
  \mathcal{R}_k = \{i \mid (x_i, y_i) \in \mathcal{D}_v,\; y_i = k,\; \hat{y}_i = -1\}, \qquad
  \mathcal{U} = \{i \mid x_i \in \mathcal{D}_u,\; \forall j,\; L_{\mathcal{D}_u}[i, j] = -1\}. \tag{3}
  $$

  Each $\mathcal{R}_k$ and $\mathcal{U}$ is clustered separately with TF-IDF and $k$-means, selecting centroid-nearest examples and top-weighted terms. Per-class sampling ensures minority-class residual samples remain visible, while clustering surfaces distinct intra-class patterns.

- *Cross-set discriminative terms.* For a candidate term $w$ and class $k$, using **document frequency** (number of samples containing $w$), let $n_v(w)$ be its count in $\mathcal{D}_v$, $s_{v,k}(w)$ its class-$k$ dev count, $m_{v,k}(w)$ its count in class-$k$ residual samples $\mathcal{R}_k$, and $n_u(w)$ its count in unlabeled residual samples $\mathcal{U}$. We use the **Wilson lower bound** $p_{\mathrm{lb},k}(w)$ of empirical precision $s_{v,k}(w) / n_v(w)$ (confidence parameter in Appendix A.1) to discount rare occurrences, ranking qualifying terms by:

  $$
  g_k(w) = p_{\mathrm{lb},k}(w)\, \log\!\bigl(1 + m_{v,k}(w)\bigr)\, \log\!\bigl(1 + n_u(w)\bigr). \tag{4}
  $$

  This score balances precision confidence, current dev coverage gaps, and frequency in unlabeled residual samples.

  Terms with high dev precision but minimal support in $\mathcal{D}_u$ are separately flagged as *caution terms* to deter overfitting to dev-specific words.

- *Text structure summary.* Length, punctuation, URL, and multi-line distributions of uncovered texts provide non-keyword cues.

**Faulty-LF Feedback ($\mathcal{F}_{\mathrm{ref}}$).** When multiple LFs vote together, an LF's individual mistakes do not always reduce aggregate performance. We measure each rule's set-level effect via **Leave-One-Rule-Out Analysis**—dropping $\lambda_j$'s column from the dev voting matrix and re-aggregating to compute the change in net labeling utility:

$$
d_j = Q(\Lambda \setminus \{\lambda_j\}) - Q(\Lambda). \tag{5}
$$

A positive $d_j > 0$ means removing $\lambda_j$ directly increases net labeling utility. Combining $d_j$ with dev error count, individual precision, and unlabeled voting conflict rate via a composite ranking isolates a small subset of problematic LFs $\Lambda_{\mathrm{bad}} \subseteq \Lambda$ (Appendix A.1). For each $\lambda_j \in \Lambda_{\mathrm{bad}}$, $\mathcal{F}_{\mathrm{ref}}$ includes only its source code, per-LF metrics, and representative dev mislabeling and unlabeled conflict examples. When $\Lambda_{\mathrm{bad}} = \emptyset$, the refinement agent is skipped. Figure 2 shows an actual pair of $(\mathcal{F}_{\mathrm{gen}}, \mathcal{F}_{\mathrm{ref}})$ packages extracted from YouTube ($v_2$).

![Figure 2: Concrete dual-feedback packages on YouTube (v2)](图片和附件/fig_dual_feedback_card.png)

## 4.2 Parallel Rule Generation and Refinement

ResCo-LF separates new rule discovery and rule repair into two parallel LLM agents over $\mathcal{F}_{\mathrm{gen}}$ and $\mathcal{F}_{\mathrm{ref}}$, each directly emitting executable Python edits:

- **Generation Agent ($\mathcal{F}_{\mathrm{gen}} \mapsto \mathcal{P}_{\mathrm{gen}}$).** Guided by $\mathcal{Y}_{\mathrm{pri}}$, residual sample clusters, ranked terms, and structure summaries, this agent proposes complementary pure-Python `add` LFs—spanning keyword/regex, weighted scoring, and structural/contextual checks—while avoiding duplicates in the LF summary and flagged caution terms.
- **Refinement Agent ($\mathcal{F}_{\mathrm{ref}} \mapsto \mathcal{P}_{\mathrm{ref}}$).** Run in parallel whenever $\Lambda_{\mathrm{bad}} \neq \emptyset$, this agent inspects each rule in $\Lambda_{\mathrm{bad}}$ alongside $d_j$ and error/conflict examples to propose either a **modification (`modify`)** (narrowing triggers, adding negation/contrast exclusions, or requiring supporting cues) or a **deletion (`delete`)** when $d_j > 0$ and tightening is ineffective. Edits are instructed to generalize beyond specific error instances.

Both agents output edits in the unified format $o = (a_o, n_o, f_o)$, merged into candidate pool $\mathcal{P} = \mathcal{P}_{\mathrm{gen}} \cup \mathcal{P}_{\mathrm{ref}}$. Continuing the YouTube example from Figure 2, Figure 3 shows how `add` edits from `GenAgent` cover abstained texts while `modify` on $\lambda_{\mathrm{op}}$ resolves both dev mislabeling and unlabeled voting ties.

![Figure 3: Running example of proposed edits and voting changes on YouTube (v2 to v3)](图片和附件/fig_running_example.png)

## 4.3 Set-level Selection and Update Acceptance

**Validation and Unlabeled Coverage Filter.** Each candidate $o \in \mathcal{P}$ undergoes syntax/interface checks and trial execution on $\mathcal{D}_v$ and $\mathcal{D}_u$ to verify outputs in $\mathcal{Y} \cup \{-1\}$. Cached vote columns allow evaluating edit combinations by adding, replacing, or dropping columns without re-running existing LFs. For `add` candidates, rules with zero hits or insufficient coverage on $\mathcal{D}_u$ relative to $\mathcal{D}_v$ are filtered out (Appendix A.3), yielding $\mathcal{P}_{\mathrm{valid}}$.

**Set-level Selection Score.** Maximizing raw $Q(\Lambda)$ alone on a small $\mathcal{D}_v$ can favor brittle edits or elevate the unlabeled voting conflict rate. We therefore apply **Stratified Subset Stability Evaluation**: rather than performing cross-validation, we partition $\mathcal{D}_v$ into $F$ disjoint class-stratified subsets $\{\mathcal{D}_{v,f}\}_{f=1}^{F}$ (ensuring $M_{k,f} \ge 1$ for every class; adaptive partitioning details in Appendix A.4) and regularize candidate selection with the spread of net labeling utility across subsets:

$$
Q_f(\Lambda) = \frac{1}{K} \sum_{k=0}^{K-1} \frac{C_{k,f}(\Lambda) - \alpha W_{k,f}(\Lambda)}{M_{k,f}}, \qquad
\sigma_F(\Lambda) = \sqrt{\frac{1}{F} \sum_{f=1}^{F} \bigl(Q_f(\Lambda) - \bar{Q}_F(\Lambda)\bigr)^2}, \tag{6}
$$

where $\bar{Q}_F(\Lambda) = \frac{1}{F}\sum_{f=1}^{F} Q_f(\Lambda)$. The **Set-level Selection** score is:

$$
S(\Lambda) = Q(\Lambda) - \beta\,\sigma_F(\Lambda) - \gamma\,\operatorname{Conflict}(\Lambda, \mathcal{D}_u), \tag{7}
$$

where $\beta, \gamma \ge 0$ weight the penalties on inter-subset utility fluctuation and unlabeled voting conflict rate.

**Greedy Selection with Backward Pruning.** Since LFs interact under majority voting, individually accurate edits can conflict with previously selected ones. Starting from $\Lambda_{\mathrm{cur}} = \Lambda^{(t)}$ and $\mathcal{O} = \emptyset$, we select at most $B$ edits (at most one per target LF) in two passes:

- *Forward greedy selection.* At each step, we recompute each remaining edit's marginal gain relative to $\Lambda_{\mathrm{cur}}$:

  $$
  \Delta S(o \mid \Lambda_{\mathrm{cur}}) = S(\Lambda_{\mathrm{cur}} \oplus o) - S(\Lambda_{\mathrm{cur}}), \qquad
  \Delta Q(o \mid \Lambda_{\mathrm{cur}}) = Q(\Lambda_{\mathrm{cur}} \oplus o) - Q(\Lambda_{\mathrm{cur}}). \tag{8}
  $$

  We add $o^* = \arg\max_o \Delta S(o \mid \Lambda_{\mathrm{cur}})$ subject to $\Delta S > 0$ and $\Delta Q \ge 0$, updating $\Lambda_{\mathrm{cur}} \leftarrow \Lambda_{\mathrm{cur}} \oplus o^*$ until $|\mathcal{O}| = B$ or no valid edit improves $S$. Per-step recomputation accounts for overlaps and ties introduced by earlier picks.

- *Backward pruning.* If $|\mathcal{O}| > 1$, we test dropping each edit in $\mathcal{O}$ and remove it whenever the remaining subset maintains or improves both $Q$ and $S$ (within tolerance), repeating until convergence. Minimum LF count under deletion, empty-selection fallback, and optional low-gain single-LF repair are detailed in Appendix A.4.

Figure 4 completes the YouTube ($v_2 \to v_3$) trace, showing how recomputing $\Delta S$ discounts overlapping edits ($+a_3$), blocks conflicting deletion on the same LF ($-d_1$), and skips high-precision yet redundant candidates ($+a_4$).

![Figure 4: Greedy selection with marginal-gain recomputation on YouTube (v2 to v3)](图片和附件/fig_greedy_selection.png)

**Update Acceptance.** Applying $\mathcal{O}^{(t)}$ yields candidate $\widetilde{\Lambda}^{(t+1)} = \Lambda^{(t)} \oplus \mathcal{O}^{(t)}$, which replaces $\Lambda^{(t)}$ only if full-dev net labeling utility improves by more than $\epsilon > 0$:

$$
A^{(t)} = \mathbf{1}\!\left[Q\bigl(\widetilde{\Lambda}^{(t+1)}\bigr) > Q\bigl(\Lambda^{(t)}\bigr) + \epsilon\right]. \tag{9}
$$

If $A^{(t)} = 1$, we commit $\Lambda^{(t+1)} = \widetilde{\Lambda}^{(t+1)}$ and reset the rejection counter; otherwise we keep $\Lambda^{(t)}$ and pass a brief rejection note to the next round. Accepted versions never decrease $Q$ on $\mathcal{D}_v$. Optimization halts after $P$ consecutive rejected valid proposals or $T_{\max}$ rounds.

**Weak-Label Generation.** After termination, frozen $\Lambda^* = \Lambda^{(T)}$ is applied to $\mathcal{D}_u$ with aggregator $a \in \{\text{Snorkel}, \text{simple\_vote}\}$, dropping abstentions to form the weakly labeled training set:

$$
\widetilde{\mathcal{D}}_{u,a}^{*} = \left\{(x_i, \hat{y}_{i,a}^{*}) \mid x_i \in \mathcal{D}_u,\; \hat{y}_{i,a}^{*} \neq -1\right\}, \tag{10}
$$

which trains downstream classifiers evaluated on $\mathcal{D}_{te}$ (Section 5).

---

# Appendix A: Implementation Details and Default Hyperparameters

Full implementation scripts and auxiliary engineering constants are released in our codebase; below we summarize the core implementation details and default hyperparameters required for reproduction.

## A.1 Diagnostic Feedback Construction

- **Coverage Metrics and LF Summary.** Dataset-level LF coverage and output coverage are $C_{\mathrm{LF}}(\Lambda, \mathcal{D}) = \frac{1}{|\mathcal{D}|}\sum_i \mathbf{1}[\exists j,\, L_{\mathcal{D}}(\Lambda)[i, j] \neq -1]$ and $C_{\mathrm{out}}(\Lambda, \mathcal{D}) = \frac{1}{|\mathcal{D}|}\sum_i \mathbf{1}[\hat{y}_i(\Lambda) \neq -1]$. Default priority threshold is $\tau_u = 0.75$. Each row of the LF summary lists function name, dev hit count and vote distribution, hit precision, training coverage, and voting conflict rate.
- **Residual Clustering and Truncation.** Residual samples $\mathcal{R}_k$ and $\mathcal{U}$ are clustered using TF-IDF (char 2–4 grams for Chinese; word 1–2 grams for English) and mini-batch $k$-means, with up to 3 clusters × 3 exemplars per class for binary tasks and 2 × 2 for multi-class tasks and $\mathcal{U}$ (adaptively reducing $k$ or keeping all samples as one group when sparse). Clustering and selection run on full raw texts; only afterward are over-length exemplars truncated by preserving head, tail, and middle spans around cluster or contrast terms.
- **Term Document Frequency and Wilson Lower Bound.** Counts $n_v(w), s_{v,k}(w), m_{v,k}(w), n_u(w)$ measure **document frequency** (number of samples containing $w$, rather than total token occurrences). We use the 90% one-sided Wilson lower bound ($z = 1.28$):
  $$
  p_{\mathrm{lb},k}(w) = \max\!\left(0,\; \frac{\hat{p} + \frac{z^2}{2n} - z\sqrt{\frac{\hat{p}(1-\hat{p}) + \frac{z^2}{4n}}{n}}}{1 + \frac{z^2}{n}}\right), \qquad n = n_v(w),\;\hat{p} = \frac{s_{v,k}(w)}{n_v(w)}.
  $$
  Terms meeting baseline dev precision and unlabeled support thresholds are ranked descending by $g_k(w)$; high-dev-precision terms with negligible support in $\mathcal{D}_u$ are flagged separately as caution terms.
- **Problematic LF Selection ($\Lambda_{\mathrm{bad}}$).** Existing LFs are ranked by a composite severity score prioritizing positive leave-one-rule-out utility gain ($d_j > 0$), followed by dev mislabeling/low precision and elevated unlabeled voting conflict rate. Up to $K_{\mathrm{bad}} = 3$ highest-risk LFs exceeding the activation threshold are selected into $\Lambda_{\mathrm{bad}}$, each paired with up to 4 dev error examples and 3 train conflict examples.

## A.2 Rule Format and Prompt Constraints

All LFs are pure-Python functions `def lf_name(text) -> int` without external models, returning a class label or `-1`. Generation supports three general rule patterns—keyword/regex matching, weighted polarity scoring (upweighting post-contrast and closing segments), and structural/contextual checks—while instructing the model to avoid duplicating existing LFs or using caution terms. Refinement prompts require generalizable boundary conditions rather than hardcoding specific error instances.

## A.3 Verification, Caching, and Unlabeled Coverage Filter

Each candidate passes interface and AST syntax checks and trial execution on $\mathcal{D}_v, \mathcal{D}_u$ verifying outputs in $\mathcal{Y} \cup \{-1\}$; vote columns are cached so `add`/`modify`/`delete` update voting matrices incrementally. For `add` candidates, rules that abstain everywhere, fall below a corpus-scaled minimum unlabeled hit count, or exhibit severe hit-rate collapse from $\mathcal{D}_v$ to $\mathcal{D}_u$ are discarded.

## A.4 Set-level Selection Details

- **Stratified Subset Partitioning.** The subset count is set adaptively to $F = \max\!\bigl(2,\, \min(F_{\max},\, \min_{k \in \mathcal{Y}} M_k)\bigr)$ (default $F_{\max} = 5$, fixed seed round-robin per class), guaranteeing $M_{k,f} \ge 1$ for every class whenever $\min_k M_k \ge 2$.
- **Numerical Tolerances.** Forward greedy selection requires $\Delta S > 10^{-6}$ and $\Delta Q \ge -10^{-6}$; backward pruning removes an edit whenever $S(\Lambda_{\mathrm{trial}}) \ge S(\Lambda_{\mathrm{cur}}) - 10^{-7}$ and exact $Q(\Lambda_{\mathrm{trial}}) \ge Q(\Lambda_{\mathrm{cur}})$.
- **Deletion Floor and Empty-Selection Fallback.** Deletions retain at least $m_{\min} = 3$ LFs; if forward selection returns empty while $\mathcal{P}_{\mathrm{valid}} \neq \emptyset$, the single edit maximizing $\Delta S$ (tie-breaking by $\Delta Q$) is forwarded to acceptance testing.
- **Optional Low-Gain Single-LF Repair.** When the initial subset yields a small dev-set gain $\Delta Q$, at most one rejected `add`/`modify` candidate showing both correct dev hits and novel unlabeled coverage alongside local dev errors undergoes one targeted boundary refinement before re-verification and re-selection.

## A.5 Aggregation and Default Hyperparameters

Let $n_{ic}(\Lambda, \mathcal{D}) = \sum_{j=1}^{|\Lambda|}\mathbf{1}[L_{\mathcal{D}}(\Lambda)[i, j] = c]$ and $s_i(\Lambda, \mathcal{D}) = \sum_{c \in \mathcal{Y}} n_{ic}(\Lambda, \mathcal{D})$. Simple majority voting scores class $c$ as $n_{ic}/s_i$ when $s_i > 0$, outputting $-1$ on zero votes or ties. Snorkel fits a label model on $L_{\mathcal{D}_u}(\Lambda)$ using dev-estimated class priors $\pi_c = \frac{1}{M}\sum_{(x, y) \in \mathcal{D}_v}\mathbf{1}[y = c]$. Downstream TF-IDF + Logistic Regression and BERT classifiers are trained on $\widetilde{\mathcal{D}}_{u,a}^{*}$ (selecting hyperparameters/checkpoints only on $\mathcal{D}_v$) and evaluated on $\mathcal{D}_{te}$ with Accuracy and Macro-F1 (Section 5).

| Symbol | Meaning | Default |
| :---: | :--- | :---: |
| $B$ | Max edits per round | $5$ |
| $\alpha$ | Error penalty weight in $Q(\Lambda)$ | $1$ |
| $\tau_u$ | Priority-class net labeling utility threshold | $0.75$ |
| $z$ | Wilson lower-bound parameter (90% one-sided) | $1.28$ |
| $K_{\mathrm{bad}}$ | Max problematic LFs per round in $\Lambda_{\mathrm{bad}}$ | $3$ |
| $F_{\max}$ | Max stratified dev subsets for $\sigma_F(\Lambda)$ | $5$ |
| $\beta$ | Inter-subset fluctuation weight in $S(\Lambda)$ | $0.25$ |
| $\gamma$ | Voting conflict rate weight in $S(\Lambda)$ | $0.05$ |
| $\epsilon$ | Acceptance net labeling utility margin | $0.01$ |
| $P$ | Rejection patience | $3$ |
