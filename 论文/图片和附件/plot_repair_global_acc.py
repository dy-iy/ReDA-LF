"""绘制 5.2.0 修复前后质量对比柱状图（仅本文简单投票 MV，一任务一色，突出修复前后变化）。"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np


OUT_DIR = Path(__file__).resolve().parent

TASKS = ["SMS", "YouTube", "IMDb", "Yelp", "AGNews", "EDOS", "YCS", "Avg."]

# 本文方法（简单投票 MV）测试集全量准确率 Global Acc.（单位：%）
BEFORE_ACC = [6.00, 28.00, 13.04, 19.03, 23.67, 1.47, 24.10, 16.47]
AFTER_ACC = [81.80, 72.80, 61.52, 66.21, 47.34, 40.73, 69.17, 62.80]

# 一任务一色（和谐低饱和学术色板，Avg. 用深红突出）
TASK_COLORS = [
    "#3B7EA1",  # SMS: 钴蓝
    "#E07A5F",  # YouTube: 陶红
    "#4D9F70",  # IMDb: 翠绿
    "#8A6BBF",  # Yelp: 雅紫
    "#D49A2A",  # AGNews: 琥珀金
    "#359B96",  # EDOS: 青绿
    "#C86284",  # YCS: 玫瑰粉
    "#C83E4D",  # Avg.: 深红强调
]


def mix_color(hex_color, target="#FFFFFF", ratio=0.62):
    c1 = np.array(mcolors.to_rgb(hex_color))
    c2 = np.array(mcolors.to_rgb(target))
    return mcolors.to_hex(c1 * (1 - ratio) + c2 * ratio)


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


def main():
    setup_style()
    fig, ax = plt.subplots(figsize=(14.6, 6.2), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("#FFFFFF")

    n = len(TASKS)
    step = 1.15
    centers = np.arange(n) * step
    w = 0.34
    gap = 0.04
    x_before = centers - (w / 2 + gap / 2)
    x_after = centers + (w / 2 + gap / 2)

    # 高亮 Avg. 区域
    avg_x = centers[-1]
    ax.axvspan(avg_x - step * 0.48, avg_x + step * 0.48, color="#FAF5EE", zorder=0)
    ax.axvline(avg_x - step * 0.50, color="#D4C4B2", linestyle="--", linewidth=1.0, zorder=1)

    ax.yaxis.grid(True, linestyle="--", linewidth=0.65, color="#DCDCDC", alpha=0.9, zorder=0)
    ax.set_axisbelow(True)

    for i in range(n):
        base = TASK_COLORS[i]
        light = mix_color(base, "#FFFFFF", ratio=0.64)
        dark = mix_color(base, "#000000", ratio=0.25)
        badge_bg = mix_color(base, "#FFFFFF", ratio=0.86)

        b_val = BEFORE_ACC[i]
        a_val = AFTER_ACC[i]
        delta = a_val - b_val

        # 修复前（浅色 + 斜线纹理）
        ax.bar(
            x_before[i],
            b_val,
            width=w,
            color=light,
            edgecolor=base,
            hatch="///",
            linewidth=0.95,
            zorder=3,
        )
        # 修复后（高饱和纯色）
        ax.bar(
            x_after[i],
            a_val,
            width=w,
            color=base,
            edgecolor=dark,
            linewidth=1.05,
            zorder=3,
        )

        # 柱顶具体数值
        ax.text(
            x_before[i],
            b_val + 1.1,
            f"{b_val:.2f}",
            ha="center",
            va="bottom",
            fontsize=8.2,
            color=dark,
            zorder=4,
        )
        ax.text(
            x_after[i],
            a_val + 1.1,
            f"{a_val:.2f}",
            ha="center",
            va="bottom",
            fontsize=8.7,
            fontweight="bold",
            color=dark,
            zorder=4,
        )

        # 修复前后增量括号与徽章
        y_bracket = max(b_val, a_val) + 6.8
        tick_drop = 1.6
        ax.plot(
            [x_before[i], x_before[i], x_after[i], x_after[i]],
            [y_bracket - tick_drop, y_bracket, y_bracket, y_bracket - tick_drop],
            color=base,
            linewidth=1.15,
            zorder=4,
        )
        ax.plot(
            x_after[i],
            y_bracket,
            marker="^",
            markersize=3.8,
            color=base,
            zorder=5,
        )
        ax.text(
            centers[i],
            y_bracket + 1.6,
            f"+{delta:.2f}",
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight="bold",
            color=dark,
            bbox=dict(
                boxstyle="round,pad=0.24,rounding_size=0.30",
                facecolor=badge_bg,
                edgecolor=base,
                linewidth=0.95,
            ),
            zorder=6,
        )

    ax.set_xlim(centers[0] - step * 0.56, centers[-1] + step * 0.56)
    ax.set_ylim(0, 102)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_xticks(centers)
    ax.set_xticklabels(TASKS, fontsize=11.0, fontweight="bold")
    for idx, tick_label in enumerate(ax.get_xticklabels()):
        tick_label.set_color(mix_color(TASK_COLORS[idx], "#000000", ratio=0.20))

    ax.set_ylabel("Global Acc. (%)", fontsize=11.8, fontweight="bold", labelpad=8)
    ax.tick_params(axis="y", labelsize=9.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # 顶部图例（用中性灰展示填充样式含义，避免与任务颜色混淆）
    legend_handles = [
        Patch(facecolor="#D9DDE2", edgecolor="#5A6470", hatch="///", linewidth=0.95, label="修复前（初始 v1，简单投票）"),
        Patch(facecolor="#5A6470", edgecolor="#2E353D", linewidth=1.05, label="修复后（最终版，简单投票）"),
    ]
    fig.suptitle(
        "各任务规则修复前后的全量测试集准确率（Global Acc.）对比",
        fontsize=14.5,
        fontweight="bold",
        y=0.975,
    )
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.915),
        ncol=2,
        frameon=True,
        facecolor="#FAFAFA",
        edgecolor="#DCDCDC",
        fontsize=10.0,
        handlelength=2.0,
        columnspacing=2.4,
    )

    plt.subplots_adjust(left=0.062, right=0.985, top=0.825, bottom=0.085)

    png_path = OUT_DIR / "repair_global_acc.png"
    pdf_path = OUT_DIR / "repair_global_acc.pdf"
    fig.savefig(png_path, dpi=300)
    fig.savefig(pdf_path)
    plt.close(fig)
    print(f"Saved: {png_path} & {pdf_path}")


if __name__ == "__main__":
    main()
