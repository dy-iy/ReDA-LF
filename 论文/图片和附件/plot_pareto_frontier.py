"""Generate ACL-style Pareto Frontier plots (English & Chinese) for ResCo-LF Section 5.3.

All numbers reflect verified 7-dataset averages with full-attempt accounting
(including rejected rounds on IMDb v5 and EDOS v6) and complete 7-task DeepSeek 3-shot.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np


OUT_DIR = Path(__file__).resolve().parent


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


def draw_pareto(lang: str = "en") -> None:
    configure_style(lang)

    # Palette harmonized with fig_iteration_dynamics.png & fig_greedy_selection.png
    C_OURS = "#C0392B"        # Crimson red (ResCo-LF 4-round)
    C_OURS_DARK = "#8E1F1A"   # Deep burgundy (ResCo-LF Full +BERT)
    C_LLM0 = "#1D4E89"        # Deep navy (DeepSeek 0-shot)
    C_LLM3 = "#5B84B1"        # Muted slate blue (DeepSeek 3-shot)
    C_DS = "#D97706"          # Warm amber (DataSculpt Base)
    C_METAL = "#1F7A54"       # Forest teal (LF + MeTaL + BERT/LR)
    C_RC = "#7C5295"          # Muted purple (RuleCleaner)
    C_SNK = "#64748B"         # Slate gray (Fixed LFs + Snorkel)
    C_FRONT = "#C0392B"       # Pareto frontier dashed line
    C_BETTER = "#1F7A54"      # Better direction indicator

    fig, (ax1, ax2) = plt.subplots(
        1,
        2,
        figsize=(10.6, 3.65),
        dpi=300,
        gridspec_kw={"wspace": 0.19},
    )
    fig.patch.set_facecolor("white")

    # =========================================================================
    # Panel (a): Quality vs. Avg. Token Consumption (LLM Methods, 7-Task Mean)
    # =========================================================================
    ax1.set_xscale("log")
    ax1.set_xlim(54_000, 2_750_000)
    ax1.set_ylim(75.2, 94.6)

    # Subtle grid
    ax1.grid(True, which="major", linestyle="--", linewidth=0.55, color="#CBD5E1", alpha=0.8, zorder=0)
    ax1.set_axisbelow(True)

    # Pareto frontier line: 4r (+LR) -> Full (+BERT) -> DeepSeek 0-shot
    pf_a_x = [103_194, 169_996, 545_462]
    pf_a_y = [87.47, 88.51, 90.25]
    ax1.plot(
        pf_a_x,
        pf_a_y,
        linestyle="--",
        linewidth=1.5,
        color=C_FRONT,
        alpha=0.82,
        zorder=2,
        label="Pareto Frontier" if lang == "en" else "帕累托前沿",
    )

    # Dominance arrow: DataSculpt Base -> ResCo-LF (4-round, +LR)
    ax1.annotate(
        "",
        xy=(104_500, 86.75),
        xytext=(124_200, 78.85),
        arrowprops=dict(
            arrowstyle="-|>",
            color=C_OURS,
            lw=1.25,
            ls=":",
            mutation_scale=11,
            shrinkA=3,
            shrinkB=4,
        ),
        zorder=3,
    )

    # Scatter points
    ax1.scatter([103_194], [87.47], marker="*", s=240, color=C_OURS, edgecolors="#5C130C", linewidths=0.75, zorder=5)
    ax1.scatter([169_996], [88.51], marker="P", s=125, color=C_OURS_DARK, edgecolors="#420D0A", linewidths=0.75, zorder=5)
    ax1.scatter([125_298], [78.16], marker="s", s=82, color=C_DS, edgecolors="#78350F", linewidths=0.75, zorder=5)
    ax1.scatter([545_462], [90.25], marker="o", s=95, color=C_LLM0, edgecolors="#0F294A", linewidths=0.75, zorder=5)
    ax1.scatter([1_512_122], [89.79], marker="D", s=82, color=C_LLM3, edgecolors="#1E3A5F", linewidths=0.75, zorder=5)

    # Labels (Panel a)
    box_ours = dict(boxstyle="round,pad=0.28", fc="#FEF2F2", ec=C_OURS, lw=0.85, alpha=0.95)
    box_ours_dark = dict(boxstyle="round,pad=0.28", fc="#FDF2F2", ec=C_OURS_DARK, lw=0.85, alpha=0.95)
    box_llm0 = dict(boxstyle="round,pad=0.28", fc="#EFF6FF", ec=C_LLM0, lw=0.8, alpha=0.95)
    box_llm3 = dict(boxstyle="round,pad=0.28", fc="#F1F5F9", ec=C_LLM3, lw=0.8, alpha=0.95)
    box_ds = dict(boxstyle="round,pad=0.28", fc="#FFFBEB", ec=C_DS, lw=0.8, alpha=0.95)
    box_note_red = dict(boxstyle="round,pad=0.24", fc="#FFF1F2", ec="#E11D48", lw=0.65, alpha=0.92)
    box_note_blue = dict(boxstyle="round,pad=0.24", fc="#F0F9FF", ec="#0284C7", lw=0.65, alpha=0.92)

    if lang == "en":
        lbl_4r = "ResCo-LF (4r, +LR)\n103.2k, 87.47%"
        lbl_full = "ResCo-LF (Full, +BERT)\n170.0k, 88.51%"
        lbl_ds = "DataSculpt Base\n125.3k, 78.16%"
        lbl_0s = "DeepSeek 0-shot (test)\n545.5k, 90.25%"
        lbl_3s = "DeepSeek 3-shot (test)\n1.51M, 89.79%"
        note_ds = "+9.31 pp\n−17.6% tok."
        note_0s = "3.2× tokens\nfor +1.74 pp"
        better_a = "Lower cost,\nhigher F1"
        xlabel_a = "Avg. Tokens per Task (log scale)"
        ylabel_a = "7-Task Avg. Macro-F1 (%)"
        subcap_a = "(a) Quality vs. Token Cost (LLM Methods)"
    else:
        lbl_4r = "ResCo-LF (4轮, +LR)\n103.2k, 87.47%"
        lbl_full = "ResCo-LF (完整, +BERT)\n170.0k, 88.51%"
        lbl_ds = "DataSculpt Base\n125.3k, 78.16%"
        lbl_0s = "DeepSeek 0-shot (测试集)\n545.5k, 90.25%"
        lbl_3s = "DeepSeek 3-shot (测试集)\n1.51M, 89.79%"
        note_ds = "+9.31 pp\nToken −17.6%"
        note_0s = "3.2× Token\n仅换 +1.74 pp"
        better_a = "更低成本\n更高 F1"
        xlabel_a = "平均每任务总 Token 消耗（对数坐标）"
        ylabel_a = "7 任务平均 Macro-F1 (%)"
        subcap_a = "(a) 效果 vs. 平均 Token 消耗（LLM 方法）"

    # Better direction indicator (top-left, clear gap from ResCo-LF box)
    ax1.annotate(
        "",
        xy=(60_000, 93.9),
        xytext=(90_000, 92.6),
        arrowprops=dict(arrowstyle="-|>", color=C_BETTER, lw=1.4, mutation_scale=11),
        zorder=4,
    )
    ax1.text(
        95_000,
        93.25,
        better_a,
        fontsize=7.6,
        fontweight="bold",
        color=C_BETTER,
        va="center",
        ha="left",
        linespacing=1.15,
    )

    # Point annotations (Panel a)
    ax1.annotate(
        lbl_4r,
        xy=(103_194, 87.47),
        xytext=(120_000, 89.65),
        fontsize=7.8,
        fontweight="bold",
        color=C_OURS,
        ha="center",
        va="bottom",
        bbox=box_ours,
        arrowprops=dict(arrowstyle="-", color=C_OURS, lw=0.85, shrinkA=0, shrinkB=7),
        zorder=6,
    )
    ax1.annotate(
        lbl_full,
        xy=(169_996, 88.51),
        xytext=(245_000, 84.35),
        fontsize=7.8,
        fontweight="bold",
        color=C_OURS_DARK,
        ha="center",
        va="top",
        bbox=box_ours_dark,
        arrowprops=dict(arrowstyle="-|>", color=C_OURS_DARK, lw=0.9, mutation_scale=9, shrinkA=0, shrinkB=6),
        zorder=6,
    )
    ax1.annotate(
        lbl_ds,
        xy=(125_298, 78.16),
        xytext=(185_000, 78.16),
        fontsize=7.8,
        color="#92400E",
        ha="left",
        va="center",
        bbox=box_ds,
        arrowprops=dict(arrowstyle="-", color=C_DS, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )
    ax1.annotate(
        lbl_0s,
        xy=(545_462, 90.25),
        xytext=(545_462, 91.85),
        fontsize=7.8,
        color=C_LLM0,
        ha="center",
        va="bottom",
        bbox=box_llm0,
        arrowprops=dict(arrowstyle="-", color=C_LLM0, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )
    ax1.annotate(
        lbl_3s,
        xy=(1_512_122, 89.79),
        xytext=(1_350_000, 86.75),
        fontsize=7.8,
        color="#334155",
        ha="center",
        va="top",
        bbox=box_llm3,
        arrowprops=dict(arrowstyle="-", color=C_LLM3, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )

    # Callout badges (Panel a)
    ax1.text(
        81_000,
        82.6,
        note_ds,
        fontsize=7.3,
        fontweight="bold",
        color="#BE123C",
        ha="center",
        va="center",
        bbox=box_note_red,
        linespacing=1.18,
        zorder=6,
    )
    ax1.text(
        355_000,
        87.7,
        note_0s,
        fontsize=7.3,
        fontweight="bold",
        color="#0369A1",
        ha="center",
        va="center",
        bbox=box_note_blue,
        linespacing=1.18,
        zorder=6,
    )

    ax1.set_xticks([100_000, 200_000, 500_000, 1_000_000, 2_000_000])
    ax1.set_xticklabels(["100k", "200k", "500k", "1M", "2M"], fontsize=8.5)
    ax1.xaxis.set_minor_formatter(ticker.NullFormatter())
    ax1.set_yticks([76, 80, 84, 88, 92])
    ax1.tick_params(axis="y", labelsize=8.5)
    ax1.set_xlabel(xlabel_a, fontsize=9.0, labelpad=4)
    ax1.set_ylabel(ylabel_a, fontsize=9.0, labelpad=4)
    ax1.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", edgecolor="#CBD5E1", framealpha=0.95)
    ax1.text(0.5, -0.20, subcap_a, transform=ax1.transAxes, ha="center", va="top", fontsize=9.3, fontweight="bold")

    # =========================================================================
    # Panel (b): Quality vs. Avg. Runtime (All Methods, 7-Task Mean)
    # =========================================================================
    ax2.set_xscale("log")
    ax2.set_xlim(9, 4_600)
    ax2.set_ylim(46.5, 101.2)

    ax2.grid(True, which="major", linestyle="--", linewidth=0.55, color="#CBD5E1", alpha=0.8, zorder=0)
    ax2.set_axisbelow(True)

    # Pareto frontier line: Fixed LFs+Snorkel -> RuleCleaner -> LF+MeTaL -> ResCo-LF (4r,+LR) -> DeepSeek 0-shot
    pf_b_x = [14.65, 59.65, 279.14, 586.56, 1_523.29]
    pf_b_y = [52.23, 59.18, 79.71, 87.47, 90.25]
    ax2.plot(
        pf_b_x,
        pf_b_y,
        linestyle="--",
        linewidth=1.5,
        color=C_FRONT,
        alpha=0.82,
        zorder=2,
        label="Pareto Frontier" if lang == "en" else "帕累托前沿",
    )

    # Dominance arrow: DataSculpt Base -> ResCo-LF (4r, +LR)
    ax2.annotate(
        "",
        xy=(595, 85.8),
        xytext=(695, 79.6),
        arrowprops=dict(
            arrowstyle="-|>",
            color=C_OURS,
            lw=1.25,
            ls=":",
            mutation_scale=11,
            shrinkA=3,
            shrinkB=4,
        ),
        zorder=3,
    )

    # Scatter points (distinct marker shape for every baseline family)
    ax2.scatter([14.65], [52.23], marker="^", s=85, color=C_SNK, edgecolors="#334155", linewidths=0.75, zorder=5)
    ax2.scatter([59.65], [59.18], marker="v", s=85, color=C_RC, edgecolors="#4C1D95", linewidths=0.75, zorder=5)
    ax2.scatter([279.14], [79.71], marker="H", s=95, color=C_METAL, edgecolors="#064E3B", linewidths=0.75, zorder=5)
    ax2.scatter([700.75], [78.16], marker="s", s=80, color=C_DS, edgecolors="#78350F", linewidths=0.75, zorder=5)
    ax2.scatter([586.56], [87.47], marker="*", s=240, color=C_OURS, edgecolors="#5C130C", linewidths=0.75, zorder=5)
    ax2.scatter([861.43], [87.41], marker="*", s=195, facecolors="white", edgecolors=C_OURS, linewidths=1.35, zorder=5)
    ax2.scatter([1_523.29], [90.25], marker="o", s=95, color=C_LLM0, edgecolors="#0F294A", linewidths=0.75, zorder=5)

    # Labels (Panel b) — consistent formatting without parentheses
    box_snk = dict(boxstyle="round,pad=0.25", fc="#F8FAFC", ec=C_SNK, lw=0.75, alpha=0.95)
    box_rc = dict(boxstyle="round,pad=0.25", fc="#FAF5FF", ec=C_RC, lw=0.75, alpha=0.95)
    box_metal = dict(boxstyle="round,pad=0.25", fc="#ECFDF5", ec=C_METAL, lw=0.75, alpha=0.95)
    box_ours_hollow = dict(boxstyle="round,pad=0.25", fc="white", ec="#E57373", lw=0.8, alpha=0.95)

    if lang == "en":
        lbl_snk = "Fixed LFs + Snorkel\n14.6s, 52.23%"
        lbl_rc = "RuleCleaner\n59.7s, 59.18%"
        lbl_metal = "LF + MeTaL + BERT/LR\n279s, 79.71%"
        lbl_ds_b = "DataSculpt Base\n701s, 78.16%"
        lbl_4r_b = "ResCo-LF (4r, +LR)\n587s, 87.47%"
        lbl_full_b = "ResCo-LF (Full, +LR)\n861s, 87.41%"
        lbl_0s_b = "DeepSeek 0-shot (test)\n1,523s, 90.25%"
        note_time = "+9.31 pp\n−16.3% time"
        better_b = "Faster,\nhigher F1"
        xlabel_b = "Avg. Runtime per Task in Seconds (log scale)"
        subcap_b = "(b) Quality vs. Runtime (All Methods)"
    else:
        lbl_snk = "固定规则 + Snorkel\n14.6s, 52.23%"
        lbl_rc = "RuleCleaner\n59.7s, 59.18%"
        lbl_metal = "LF + MeTaL + BERT/LR\n279s, 79.71%"
        lbl_ds_b = "DataSculpt Base\n701s, 78.16%"
        lbl_4r_b = "ResCo-LF (4轮, +LR)\n587s, 87.47%"
        lbl_full_b = "ResCo-LF (完整, +LR)\n861s, 87.41%"
        lbl_0s_b = "DeepSeek 0-shot (测试集)\n1,523s, 90.25%"
        note_time = "+9.31 pp\n耗时 −16.3%"
        better_b = "更低耗时\n更高 F1"
        xlabel_b = "平均每任务总耗时（秒，对数坐标）"
        subcap_b = "(b) 效果 vs. 平均总耗时（全方法对比）"

    # Better direction indicator (top-left)
    ax2.annotate(
        "",
        xy=(11.5, 98.4),
        xytext=(24, 94.2),
        arrowprops=dict(arrowstyle="-|>", color=C_BETTER, lw=1.4, mutation_scale=11),
        zorder=4,
    )
    ax2.text(
        26,
        96.3,
        better_b,
        fontsize=7.6,
        fontweight="bold",
        color=C_BETTER,
        va="center",
        ha="left",
        linespacing=1.15,
    )

    ax2.annotate(
        lbl_snk,
        xy=(14.65, 52.23),
        xytext=(25, 50.8),
        fontsize=7.3,
        color="#334155",
        ha="left",
        va="center",
        bbox=box_snk,
        arrowprops=dict(arrowstyle="-", color=C_SNK, lw=0.75, shrinkA=0, shrinkB=5),
        zorder=6,
    )
    ax2.annotate(
        lbl_rc,
        xy=(59.65, 59.18),
        xytext=(108, 58.6),
        fontsize=7.3,
        color="#5B21B6",
        ha="left",
        va="center",
        bbox=box_rc,
        arrowprops=dict(arrowstyle="-", color=C_RC, lw=0.75, shrinkA=0, shrinkB=5),
        zorder=6,
    )
    ax2.annotate(
        lbl_metal,
        xy=(279.14, 79.71),
        xytext=(138, 80.2),
        fontsize=7.3,
        color="#065F46",
        ha="right",
        va="center",
        bbox=box_metal,
        arrowprops=dict(arrowstyle="-", color=C_METAL, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )
    ax2.annotate(
        lbl_4r_b,
        xy=(586.56, 87.47),
        xytext=(245, 93.8),
        fontsize=7.6,
        fontweight="bold",
        color=C_OURS,
        ha="center",
        va="bottom",
        bbox=box_ours,
        arrowprops=dict(arrowstyle="-|>", color=C_OURS, lw=0.9, mutation_scale=9, shrinkA=0, shrinkB=7),
        zorder=6,
    )
    ax2.annotate(
        lbl_0s_b,
        xy=(1_523.29, 90.25),
        xytext=(1_550, 94.6),
        fontsize=7.5,
        color=C_LLM0,
        ha="center",
        va="bottom",
        bbox=box_llm0,
        arrowprops=dict(arrowstyle="-", color=C_LLM0, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )
    ax2.annotate(
        lbl_full_b,
        xy=(861.43, 87.41),
        xytext=(2_100, 82.8),
        fontsize=7.3,
        color=C_OURS,
        ha="center",
        va="top",
        bbox=box_ours_hollow,
        arrowprops=dict(arrowstyle="-", color=C_OURS, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )
    ax2.annotate(
        lbl_ds_b,
        xy=(700.75, 78.16),
        xytext=(1_280, 70.6),
        fontsize=7.4,
        color="#92400E",
        ha="center",
        va="top",
        bbox=box_ds,
        arrowprops=dict(arrowstyle="-", color=C_DS, lw=0.8, shrinkA=0, shrinkB=6),
        zorder=6,
    )

    # Callout badge (Panel b)
    ax2.text(
        335,
        69.2,
        note_time,
        fontsize=7.2,
        fontweight="bold",
        color="#BE123C",
        ha="center",
        va="center",
        bbox=box_note_red,
        linespacing=1.18,
        zorder=6,
    )
    ax2.annotate(
        "",
        xy=(635, 82.5),
        xytext=(425, 72.3),
        arrowprops=dict(arrowstyle="-", color="#E11D48", lw=0.75, ls="-", alpha=0.7),
        zorder=4,
    )

    ax2.set_xticks([10, 30, 100, 300, 1_000, 3_000])
    ax2.set_xticklabels(["10", "30", "100", "300", "1k", "3k"], fontsize=8.5)
    ax2.xaxis.set_minor_formatter(ticker.NullFormatter())
    ax2.set_yticks([50, 60, 70, 80, 90])
    ax2.tick_params(axis="y", labelsize=8.5)
    ax2.set_xlabel(xlabel_b, fontsize=9.0, labelpad=4)
    ax2.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", edgecolor="#CBD5E1", framealpha=0.95)
    ax2.text(0.5, -0.20, subcap_b, transform=ax2.transAxes, ha="center", va="top", fontsize=9.3, fontweight="bold")

    fig.subplots_adjust(left=0.065, right=0.985, top=0.96, bottom=0.20)

    if lang == "en":
        fig.savefig(OUT_DIR / "fig_pareto_frontier.png", dpi=300, bbox_inches="tight", pad_inches=0.06)
        fig.savefig(OUT_DIR / "fig_pareto_frontier.pdf", bbox_inches="tight", pad_inches=0.06)
    else:
        fig.savefig(OUT_DIR / "fig_pareto_frontier_zh.png", dpi=300, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


if __name__ == "__main__":
    draw_pareto("en")
    draw_pareto("zh")
    print("Saved Pareto frontier figures successfully.")
