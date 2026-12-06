"""绘制 5.2.1 下游分类性能对比大图（2×4 子图网格），分别输出 Accuracy 与 Macro-F1 两张高分辨率图表。"""

from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator
import numpy as np


OUT_DIR = Path(__file__).resolve().parent

DATASETS = ["SMS", "YouTube", "IMDb", "Yelp", "AGNews", "EDOS", "YCS", "Avg."]

METHODS = [
    ("DeepSeek 0-shot", "0-shot", "#5B8DB8"),
    ("DeepSeek 3-shot", "3-shot", "#93BFE3"),
    ("LF + MeTaL + BERT/LR", "LF+MeTaL", "#8FB39A"),
    ("DataSculpt Base", "DataSculpt", "#E2A65A"),
    ("简单投票+LR（本文）", "简单投票+LR", "#D1495B"),
]

# 数据来自论文 5.2.1 下游分类性能表（单位：%）
MACRO_F1 = {
    "SMS":     [92.86, 95.90, 83.95, 92.89, 96.37],
    "YouTube": [91.45, 88.08, 87.32, 77.27, 93.09],
    "IMDb":    [94.48, 94.23, 76.54, 79.28, 86.31],
    "Yelp":    [98.51, 98.68, 83.80, 84.71, 91.09],
    "AGNews":  [87.99, None,  83.41, 74.73, 85.41],
    "EDOS":    [68.20, 66.45, 48.21, 50.15, 62.98],
    "YCS":     [98.25, 97.62, 94.74, 88.10, 96.64],
    "Avg.":    [90.25, 90.16, 79.71, 78.16, 87.41],
}

ACCURACY = {
    "SMS":     [96.40, 98.00, 93.60, 96.60, 98.40],
    "YouTube": [91.60, 88.40, 87.60, 77.92, 93.20],
    "IMDb":    [94.44, 94.16, 76.55, 79.30, 86.32],
    "Yelp":    [98.50, 98.58, 84.08, 84.98, 91.18],
    "AGNews":  [88.14, None,  83.51, 75.30, 85.37],
    "EDOS":    [70.43, 68.13, 73.43, 73.10, 79.35],
    "YCS":     [98.28, 97.65, 94.84, 88.11, 96.71],
    "Avg.":    [91.11, 90.82, 84.80, 82.19, 90.08],
}


def setup_style():
    plt.rcParams.update({
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "axes.unicode_minus": False,
        "axes.edgecolor": "#4A4A4A",
        "axes.linewidth": 0.9,
        "xtick.color": "#2B2B2B",
        "ytick.color": "#2B2B2B",
        "text.color": "#1F1F1F",
    })


def compute_ylim(values):
    valid = [v for v in values if v is not None]
    vmin, vmax = min(valid), max(valid)
    span = max(vmax - vmin, 6.0)
    # 留出适当底部空间突出组间差异，同时确保下界为整 5 的倍数且不低于 0
    ymin = max(0, int(math.floor((vmin - max(span * 0.45, 5.0)) / 5.0) * 5))
    ymax = min(104.0, vmax + max(span * 0.24, 3.2))
    # 若最高柱接近 100%，给数值标签留足顶部余量
    if vmax >= 96.0:
        ymax = max(ymax, vmax + 3.6)
    return ymin, ymax


def draw_grid_figure(data, metric_label, fig_title, stem):
    setup_style()
    fig, axes = plt.subplots(2, 4, figsize=(16.2, 8.2), dpi=300)
    fig.patch.set_facecolor("white")

    x = np.arange(len(METHODS))
    bar_width = 0.60
    colors = [m[2] for m in METHODS]
    short_labels = [m[1] for m in METHODS]

    for idx, ds in enumerate(DATASETS):
        ax = axes[idx // 4, idx % 4]
        vals = data[ds]
        ymin, ymax = compute_ylim(vals)
        is_avg = ds == "Avg."

        if is_avg:
            ax.set_facecolor("#FAF6F0")
        else:
            ax.set_facecolor("#FFFFFF")

        ax.yaxis.grid(True, linestyle="--", linewidth=0.6, color="#D8D8D8", alpha=0.85, zorder=0)
        ax.set_axisbelow(True)

        for i, val in enumerate(vals):
            is_ours = i == len(METHODS) - 1
            if val is None:
                # 缺失项（AGNews 3-shot）使用虚线框占位并标注待跑
                placeholder_h = ymin + (ymax - ymin) * 0.08
                ax.bar(
                    x[i],
                    placeholder_h - ymin,
                    bottom=ymin,
                    width=bar_width,
                    facecolor="#F2F2F2",
                    edgecolor="#B0B0B0",
                    linestyle="--",
                    linewidth=0.9,
                    zorder=2,
                )
                ax.text(
                    x[i],
                    placeholder_h + (ymax - ymin) * 0.025,
                    "待跑",
                    ha="center",
                    va="bottom",
                    fontsize=8.2,
                    color="#777777",
                    style="italic",
                )
                continue

            ax.bar(
                x[i],
                val - ymin,
                bottom=ymin,
                width=bar_width,
                color=colors[i],
                edgecolor="#8C2130" if is_ours else "#333333",
                linewidth=1.25 if is_ours else 0.55,
                zorder=3,
            )
            ax.text(
                x[i],
                val + (ymax - ymin) * 0.018,
                f"{val:.2f}",
                ha="center",
                va="bottom",
                fontsize=8.3 if not is_ours else 8.7,
                fontweight="bold" if is_ours else "normal",
                color="#9E2031" if is_ours else "#222222",
                zorder=4,
            )

        ax.set_title(
            f"{ds}*" if is_avg else ds,
            fontsize=12.5,
            fontweight="bold",
            pad=8,
            color="#9E2031" if is_avg else "#1A1A1A",
        )
        ax.set_ylim(ymin, ymax)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5, integer=True))
        # 不显示超过 100% 的纵轴刻度，同时保留顶部文字余量
        ticks = [t for t in ax.get_yticks() if ymin <= t <= 100]
        ax.set_yticks(ticks)
        ax.set_xticks(x)
        ax.set_xticklabels(short_labels, fontsize=8.4, rotation=22, ha="right")
        # 高亮最后一个刻度（简单投票+LR）
        tick_labels = ax.get_xticklabels()
        tick_labels[-1].set_fontweight("bold")
        tick_labels[-1].set_color("#9E2031")

        # 仅每行第一列标注纵轴名称，避免重复拥挤
        if idx % 4 == 0:
            ax.set_ylabel(f"{metric_label} (%)", fontsize=10.5, fontweight="bold", labelpad=6)

        ax.tick_params(axis="y", labelsize=8.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        if is_avg:
            for side in ("left", "bottom"):
                ax.spines[side].set_color("#9E2031")
                ax.spines[side].set_linewidth(1.1)

    # 顶部共享图例
    legend_handles = [
        Patch(
            facecolor=color,
            edgecolor="#8C2130" if i == len(METHODS) - 1 else "#333333",
            linewidth=1.25 if i == len(METHODS) - 1 else 0.6,
            label=full_name,
        )
        for i, (full_name, _, color) in enumerate(METHODS)
    ]
    fig.suptitle(fig_title, fontsize=15.0, fontweight="bold", y=0.98)
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.935),
        ncol=5,
        frameon=True,
        facecolor="#FAFAFA",
        edgecolor="#DCDCDC",
        fontsize=9.6,
        handlelength=1.5,
        columnspacing=1.5,
    )

    fig.text(
        0.5,
        0.012,
        "* 注：AGNews 上的 DeepSeek 3-shot 待跑，Avg. 中该方法的均值基于其余 6 个已完成数据集计算；本文方法仅展示简单投票+LR 配置。",
        ha="center",
        va="bottom",
        fontsize=8.8,
        color="#555555",
    )

    plt.subplots_adjust(left=0.055, right=0.985, top=0.845, bottom=0.115, wspace=0.22, hspace=0.40)

    png_path = OUT_DIR / f"{stem}.png"
    pdf_path = OUT_DIR / f"{stem}.pdf"
    fig.savefig(png_path, dpi=300)
    fig.savefig(pdf_path)
    plt.close(fig)
    print(f"Saved: {png_path} & {pdf_path}")


def main():
    draw_grid_figure(
        ACCURACY,
        metric_label="Accuracy",
        fig_title="七个数据集及均值上的下游分类 Accuracy 对比（%）",
        stem="downstream_accuracy",
    )
    draw_grid_figure(
        MACRO_F1,
        metric_label="Macro-F1",
        fig_title="七个数据集及均值上的下游分类 Macro-F1 对比（%）",
        stem="downstream_macro_f1",
    )


if __name__ == "__main__":
    main()
