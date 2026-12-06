"""绘制 5.2.3 效果–成本帕累托散点图（Macro-F1 vs. 总 Token 与 总耗时，双面板）。"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np


OUT_DIR = Path(__file__).resolve().parent


def setup_style():
    plt.rcParams.update({
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "axes.unicode_minus": False,
        "axes.edgecolor": "#444444",
        "axes.linewidth": 0.95,
        "xtick.color": "#222222",
        "ytick.color": "#222222",
        "text.color": "#1F1F1F",
    })


def fmt_tokens(val, _pos):
    if val >= 1_000_000:
        return f"{val / 1_000_000:g}M"
    if val >= 1_000:
        return f"{val / 1_000:g}k"
    return f"{val:g}"


def fmt_seconds(val, _pos):
    return f"{int(val):,}" if val >= 1 else f"{val:g}"


def main():
    setup_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.0, 5.8), dpi=300)
    fig.patch.set_facecolor("white")

    # ================= 左图 (a)：Macro-F1 vs. 平均总 Token（LLM 相关方法） =================
    ax1.set_facecolor("#FFFFFF")
    ax1.grid(True, which="major", linestyle="--", linewidth=0.65, color="#DCDCDC", alpha=0.9, zorder=0)
    ax1.grid(True, which="minor", axis="x", linestyle=":", linewidth=0.45, color="#ECECEC", alpha=0.8, zorder=0)
    ax1.set_axisbelow(True)

    # (name, avg_tokens, avg_f1, color, marker, size, label_xy_offset_pts, ha, va, is_ours)
    token_methods = [
        ("DataSculpt Base",             125_298,   78.16, "#E2A65A", "s", 130, (12, -2),   "left",  "center", False),
        ("简单投票+LR（本文）",          163_769,   87.41, "#C83E4D", "*", 380, (-12, 10),  "right", "bottom", True),
        ("DeepSeek 0-shot\n（仅测试集）", 545_462,   90.25, "#4E82B4", "o", 145, (-10, 12),  "right", "bottom", False),
        ("DeepSeek 3-shot*\n（仅 6 测试集）", 1_273_875, 90.16, "#8EB8DF", "D", 125, (-8, -15), "right", "top",    False),
    ]

    # 帕累托前沿：本文方法 -> DeepSeek 0-shot
    pareto_a_x = [163_769, 545_462]
    pareto_a_y = [87.41, 90.25]
    ax1.plot(
        pareto_a_x, pareto_a_y,
        color="#C83E4D", linestyle="--", linewidth=1.8, alpha=0.75, zorder=2,
        label="帕累托前沿（Pareto Frontier）",
    )

    # 左上角帕累托最优方向指示
    ax1.annotate(
        "更低成本 · 更高效果",
        xy=(60_000, 93.6),
        xytext=(125_000, 92.5),
        fontsize=8.6,
        fontweight="bold",
        color="#2E6B4E",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="->", color="#2E6B4E", lw=1.4),
        bbox=dict(boxstyle="round,pad=0.24", facecolor="#EEF7F1", edgecolor="#9AC7AE", lw=0.85),
        zorder=3,
    )

    # 标注 DataSculpt -> 本文 (+9.25 pp) 与 本文 -> DeepSeek 0-shot (3.33× Token)
    ax1.annotate(
        "",
        xy=(163_769, 86.75),
        xytext=(125_298, 78.75),
        arrowprops=dict(arrowstyle="->", color="#B83244", lw=1.25, ls=":"),
        zorder=2,
    )
    ax1.text(
        118_000, 82.8, "+9.25 pp\n(仅 1.31× Token)",
        ha="right", va="center", fontsize=8.2, fontweight="bold", color="#9E1B2E",
        bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFF5F6", edgecolor="#E29EA7", lw=0.75),
        zorder=6,
    )
    ax1.text(
        335_000, 87.3, "3.33× Token\n仅换 +2.84 pp",
        ha="center", va="top", fontsize=8.1, color="#3A638B", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.20", facecolor="#F2F7FC", edgecolor="#A4C4E0", lw=0.75),
        zorder=6,
    )

    for name, tx, ty, color, marker, sz, (dx, dy), ha, va, is_ours in token_methods:
        ax1.scatter(
            tx, ty,
            s=sz,
            c=color,
            marker=marker,
            edgecolors="#7C1422" if is_ours else "#2D2D2D",
            linewidths=1.3 if is_ours else 0.85,
            zorder=5 if is_ours else 4,
        )
        coord_text = f"{name}\n({tx/1000:.1f}k, {ty:.2f}%)"
        ax1.annotate(
            coord_text,
            xy=(tx, ty),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va=va,
            fontsize=8.6 if is_ours else 8.2,
            fontweight="bold" if is_ours else "normal",
            color="#9E1B2E" if is_ours else "#222222",
            bbox=dict(
                boxstyle="round,pad=0.22",
                facecolor="#FFF3F5" if is_ours else "#FFFFFF",
                edgecolor="#D1495B" if is_ours else "#D8D8D8",
                lw=0.95 if is_ours else 0.65,
                alpha=0.95,
            ),
            zorder=7 if is_ours else 6,
        )

    ax1.set_xscale("log")
    ax1.set_xlim(52_000, 2_100_000)
    ax1.set_ylim(74.5, 94.5)
    ax1.xaxis.set_major_formatter(FuncFormatter(fmt_tokens))
    ax1.set_xticks([60_000, 100_000, 200_000, 500_000, 1_000_000, 2_000_000])
    ax1.set_yticks([76, 80, 84, 88, 92])
    ax1.set_title("(a) 效果 vs. 平均总 Token 消耗（LLM 方法）", fontsize=12.0, fontweight="bold", pad=10)
    ax1.set_xlabel("平均总 Token 消耗（对数坐标）", fontsize=10.5, fontweight="bold", labelpad=6)
    ax1.set_ylabel("7 数据集平均 Macro-F1 (%)", fontsize=11.0, fontweight="bold", labelpad=6)
    ax1.tick_params(labelsize=9.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", frameon=True, facecolor="#FAFAFA", edgecolor="#DCDCDC", fontsize=8.6)

    # ================= 右图 (b)：Macro-F1 vs. 平均总耗时（全部 7 数据集同口径方法） =================
    ax2.set_facecolor("#FFFFFF")
    ax2.grid(True, which="major", linestyle="--", linewidth=0.65, color="#DCDCDC", alpha=0.9, zorder=0)
    ax2.grid(True, which="minor", axis="x", linestyle=":", linewidth=0.45, color="#ECECEC", alpha=0.8, zorder=0)
    ax2.set_axisbelow(True)

    time_methods = [
        ("Snorkel LabelModel",          14.65,   52.23, "#8C96A5", "^", 120, (10, -2),   "left",   "center", False),
        ("RuleCleaner",                 59.65,   59.18, "#7D74A8", "v", 120, (10, -2),   "left",   "center", False),
        ("LF + MeTaL + BERT/LR",        279.14,  79.71, "#6C9E7D", "P", 135, (-12, 8),   "right",  "bottom", False),
        ("DataSculpt Base",             700.75,  78.16, "#E2A65A", "s", 130, (0, -16),   "center", "top",    False),
        ("简单投票+LR（本文）",          735.86,  87.41, "#C83E4D", "*", 380, (-14, 12),  "right",  "bottom", True),
        ("DeepSeek 0-shot\n（仅测试集）", 1523.29, 90.25, "#4E82B4", "o", 145, (4, 12),    "center", "bottom", False),
    ]

    # 帕累托前沿：Snorkel -> RuleCleaner -> LF+MeTaL -> 本文 -> DeepSeek 0-shot（DataSculpt 处于前沿下方）
    pareto_b_x = [14.65, 59.65, 279.14, 735.86, 1523.29]
    pareto_b_y = [52.23, 59.18, 79.71,  87.41,  90.25]
    ax2.plot(
        pareto_b_x, pareto_b_y,
        color="#C83E4D", linestyle="--", linewidth=1.8, alpha=0.75, zorder=2,
        label="帕累托前沿（Pareto Frontier）",
    )

    # 标注 DataSculpt -> 本文 在几乎相同耗时下 +9.25 pp
    ax2.annotate(
        "",
        xy=(735.86, 86.1),
        xytext=(700.75, 79.4),
        arrowprops=dict(arrowstyle="<->", color="#B83244", lw=1.25),
        zorder=3,
    )
    ax2.text(
        850, 82.6, "+9.25 pp\n相近耗时",
        ha="left", va="center", fontsize=8.1, fontweight="bold", color="#9E1B2E",
        bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFF5F6", edgecolor="#E29EA7", lw=0.75),
        zorder=6,
    )

    # 左上角最优方向提示
    ax2.annotate(
        "更低耗时 · 更高效果",
        xy=(14, 96.5),
        xytext=(50, 92.2),
        fontsize=8.6,
        fontweight="bold",
        color="#2E6B4E",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="->", color="#2E6B4E", lw=1.4),
        bbox=dict(boxstyle="round,pad=0.24", facecolor="#EEF7F1", edgecolor="#9AC7AE", lw=0.85),
        zorder=3,
    )

    for name, tx, ty, color, marker, sz, (dx, dy), ha, va, is_ours in time_methods:
        ax2.scatter(
            tx, ty,
            s=sz,
            c=color,
            marker=marker,
            edgecolors="#7C1422" if is_ours else "#2D2D2D",
            linewidths=1.3 if is_ours else 0.85,
            zorder=5 if is_ours else 4,
        )
        coord_text = f"{name}\n({tx:,.0f}s, {ty:.2f}%)" if tx >= 100 else f"{name}\n({tx:.1f}s, {ty:.2f}%)"
        ax2.annotate(
            coord_text,
            xy=(tx, ty),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va=va,
            fontsize=8.6 if is_ours else 8.1,
            fontweight="bold" if is_ours else "normal",
            color="#9E1B2E" if is_ours else "#222222",
            bbox=dict(
                boxstyle="round,pad=0.20",
                facecolor="#FFF3F5" if is_ours else "#FFFFFF",
                edgecolor="#D1495B" if is_ours else "#D8D8D8",
                lw=0.95 if is_ours else 0.65,
                alpha=0.95,
            ),
            zorder=7 if is_ours else 6,
        )

    ax2.set_xscale("log")
    ax2.set_xlim(9, 4200)
    ax2.set_ylim(46, 100)
    ax2.xaxis.set_major_formatter(FuncFormatter(fmt_seconds))
    ax2.set_xticks([10, 30, 100, 300, 1000, 3000])
    ax2.set_yticks([50, 60, 70, 80, 90])
    ax2.set_title("(b) 效果 vs. 平均总耗时（7 数据集同口径全方法）", fontsize=12.0, fontweight="bold", pad=10)
    ax2.set_xlabel("平均总耗时（秒，对数坐标）", fontsize=10.5, fontweight="bold", labelpad=6)
    ax2.set_ylabel("7 数据集平均 Macro-F1 (%)", fontsize=11.0, fontweight="bold", labelpad=6)
    ax2.tick_params(labelsize=9.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower right", frameon=True, facecolor="#FAFAFA", edgecolor="#DCDCDC", fontsize=8.6)

    fig.suptitle(
        "分类效果与标注成本帕累托前沿分析（Macro-F1 vs. Token / 耗时）",
        fontsize=14.4,
        fontweight="bold",
        y=0.975,
    )
    plt.subplots_adjust(left=0.055, right=0.985, top=0.865, bottom=0.125, wspace=0.19)

    png_path = OUT_DIR / "pareto_quality_cost.png"
    pdf_path = OUT_DIR / "pareto_quality_cost.pdf"
    fig.savefig(png_path, dpi=300)
    fig.savefig(pdf_path)
    plt.close(fig)
    print(f"Saved: {png_path} & {pdf_path}")


if __name__ == "__main__":
    main()
