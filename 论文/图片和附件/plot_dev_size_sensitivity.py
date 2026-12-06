"""绘制 5.2.5 开发集规模敏感性分析双面板折线图（dev50 -> dev100 -> dev200 -> Full）。"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUT_DIR = Path(__file__).resolve().parent

X_LABELS = ["dev50", "dev100", "dev200", "Full"]
X = np.arange(len(X_LABELS))

# 简单投票 + LR 在 5 个任务上的 Macro-F1（%）
TASK_SERIES = [
    ("SMS",    [90.67, 92.31, 93.56, 96.37], "#3B7EA1", "o"),
    ("Yelp",   [84.01, 88.21, 90.47, 91.09], "#8A6BBF", "s"),
    ("AGNews", [81.32, 81.97, 83.99, 85.41], "#D49A2A", "^"),
    ("IMDb",   [85.40, 82.58, 79.98, 86.31], "#4D9F70", "D"),
    ("YCS",    [98.57, 97.13, 97.93, 96.64], "#C86284", "v"),
]

AVG_MV_F1 = [87.99, 88.44, 89.19, 91.16]
AVG_SN_F1 = [87.37, 88.75, 88.61, 89.72]
AVG_COV_ACC = [90.35, 92.04, 91.23, 92.58]

# 5.2.1 主实验中同 5 个任务在完整开发集上的弱监督基线 Macro-F1 均值
BASELINE_METAL = 84.49       # LF + MeTaL + BERT/LR (SMS/Yelp/AGNews/IMDb/YCS)
BASELINE_DATASCULPT = 83.94  # DataSculpt Base (SMS/Yelp/AGNews/IMDb/YCS)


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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.0, 5.8), dpi=300)
    fig.patch.set_facecolor("white")

    # ================= 左图：各任务 Macro-F1 曲线 =================
    ax1.set_facecolor("#FFFFFF")
    ax1.yaxis.grid(True, linestyle="--", linewidth=0.65, color="#DCDCDC", alpha=0.9, zorder=0)
    ax1.xaxis.grid(True, linestyle=":", linewidth=0.55, color="#E8E8E8", alpha=0.9, zorder=0)
    ax1.set_axisbelow(True)

    for name, vals, color, marker in TASK_SERIES:
        ax1.plot(
            X, vals,
            color=color,
            marker=marker,
            markersize=6.8,
            markeredgecolor="white",
            markeredgewidth=0.9,
            linewidth=2.0,
            alpha=0.92,
            label=name,
            zorder=3,
        )

    # 五任务均值加粗突出
    ax1.plot(
        X, AVG_MV_F1,
        color="#B81D33",
        linestyle="--",
        marker="*",
        markersize=10.5,
        markeredgecolor="white",
        markeredgewidth=0.7,
        linewidth=2.6,
        label="Avg.（5 任务均值）",
        zorder=5,
    )

    # 左端（dev50）与右端（Full）精准非重叠数值标注 + Avg. 全点标注
    left_offsets = {
        "YCS":    (0, 0.90),
        "SMS":    (0, 0.90),
        "IMDb":   (0, 0.85),
        "Yelp":   (0, -1.15),
        "AGNews": (0, -1.15),
    }
    right_offsets = {
        "YCS":    (0.08, 0.65),
        "SMS":    (0.08, -0.75),
        "Yelp":   (0.08, -0.85),
        "IMDb":   (0.08, 0.50),
        "AGNews": (0.08, -0.80),
    }
    for name, vals, color, _ in TASK_SERIES:
        dx_l, dy_l = left_offsets[name]
        ax1.text(
            X[0] + dx_l, vals[0] + dy_l, f"{vals[0]:.1f}",
            ha="center", va="center", fontsize=8.1, color=color, fontweight="bold", zorder=6,
        )
        dx_r, dy_r = right_offsets[name]
        ax1.text(
            X[-1] + dx_r, vals[-1] + dy_r, f"{vals[-1]:.1f}",
            ha="left", va="center", fontsize=8.1, color=color, fontweight="bold", zorder=6,
        )

    # 标注 Avg. 四个点
    avg_dy = [0.95, 1.00, -1.30, 1.05]
    for xi, yi, dy in zip(X, AVG_MV_F1, avg_dy):
        ax1.text(
            xi, yi + dy, f"{yi:.2f}",
            ha="center", va="center", fontsize=8.4, fontweight="bold", color="#9E1B2E",
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFF5F6", edgecolor="none", alpha=0.88),
            zorder=7,
        )

    ax1.set_title("(a) 各任务 Macro-F1 变化趋势（简单投票 + LR）", fontsize=12.0, fontweight="bold", pad=10)
    ax1.set_ylabel("Macro-F1 (%)", fontsize=11.0, fontweight="bold", labelpad=6)
    ax1.set_xlabel("带标签开发集规模", fontsize=10.5, fontweight="bold", labelpad=6)
    ax1.set_xticks(X)
    ax1.set_xticklabels(X_LABELS, fontsize=10.2, fontweight="bold")
    ax1.set_xlim(-0.28, 3.45)
    ax1.set_ylim(74.8, 101.2)
    ax1.set_yticks([76, 80, 84, 88, 92, 96, 100])
    ax1.tick_params(axis="y", labelsize=9.3)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(
        loc="lower left",
        ncol=3,
        frameon=True,
        facecolor="#FAFAFA",
        edgecolor="#DCDCDC",
        fontsize=8.5,
        columnspacing=1.0,
        handlelength=1.8,
    )

    # ================= 右图：均值曲线 + 全量弱监督基线参照 =================
    ax2.set_facecolor("#FFFFFF")
    ax2.yaxis.grid(True, linestyle="--", linewidth=0.65, color="#DCDCDC", alpha=0.9, zorder=0)
    ax2.xaxis.grid(True, linestyle=":", linewidth=0.55, color="#E8E8E8", alpha=0.9, zorder=0)
    ax2.set_axisbelow(True)

    # 阴影标示全量弱监督基线区间
    ax2.axhspan(78.5, BASELINE_METAL, color="#F3F5F3", alpha=0.85, zorder=0)
    ax2.axhline(
        BASELINE_METAL, color="#5A8B73", linestyle="--", linewidth=1.45, zorder=2,
        label=f"LF + MeTaL + BERT/LR（全量均值 {BASELINE_METAL:.2f}%）",
    )
    ax2.axhline(
        BASELINE_DATASCULPT, color="#C98A36", linestyle=":", linewidth=1.65, zorder=2,
        label=f"DataSculpt Base（全量均值 {BASELINE_DATASCULPT:.2f}%）",
    )

    # 三条均值曲线
    ax2.plot(
        X, AVG_COV_ACC,
        color="#3B7EA1", linestyle="-.", marker="^", markersize=7.5,
        markeredgecolor="white", markeredgewidth=0.9, linewidth=2.0,
        label="已覆盖弱标签 Acc（5 任务均值）", zorder=4,
    )
    ax2.plot(
        X, AVG_MV_F1,
        color="#C83E4D", linestyle="-", marker="o", markersize=7.8,
        markeredgecolor="white", markeredgewidth=1.0, linewidth=2.6,
        label="简单投票 + LR（Macro-F1 均值）", zorder=5,
    )
    ax2.plot(
        X, AVG_SN_F1,
        color="#E07A5F", linestyle="--", marker="s", markersize=6.8,
        markeredgecolor="white", markeredgewidth=0.9, linewidth=2.0,
        label="Snorkel + LR（Macro-F1 均值）", zorder=4,
    )

    # 右图精确标注所有点数值（手工微调避免靠近的 MV/Snorkel 重叠）
    for i in range(len(X)):
        ax2.text(
            X[i], AVG_COV_ACC[i] + 0.55, f"{AVG_COV_ACC[i]:.2f}",
            ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#2B617E", zorder=6,
        )
        # dev100 时 Snorkel (88.75) 略高于 MV (88.44)，其余点 MV 略高于 Snorkel
        if i == 1:
            mv_va, mv_dy = "top", -0.60
            sn_va, sn_dy = "bottom", 0.55
        else:
            mv_va, mv_dy = "bottom", 0.55
            sn_va, sn_dy = "top", -0.60
        ax2.text(
            X[i], AVG_MV_F1[i] + mv_dy, f"{AVG_MV_F1[i]:.2f}",
            ha="center", va=mv_va, fontsize=8.6, fontweight="bold", color="#9E1B2E", zorder=7,
        )
        ax2.text(
            X[i], AVG_SN_F1[i] + sn_dy, f"{AVG_SN_F1[i]:.2f}",
            ha="center", va=sn_va, fontsize=8.2, fontweight="bold", color="#B8563B", zorder=6,
        )

    # 双向垂直箭头直观量出 dev50 (87.99%) 相对全量最强弱监督基线 (84.49%) 的 +3.50 pp 优势
    gap_x = 0.24
    ax2.annotate(
        "",
        xy=(gap_x, AVG_MV_F1[0]),
        xytext=(gap_x, BASELINE_METAL),
        arrowprops=dict(arrowstyle="<->", color="#C83E4D", lw=1.35),
        zorder=6,
    )
    ax2.plot([0.04, gap_x + 0.04], [AVG_MV_F1[0], AVG_MV_F1[0]], color="#D87A86", linestyle=":", lw=0.9, zorder=3)
    ax2.text(
        gap_x + 0.08,
        (AVG_MV_F1[0] + BASELINE_METAL) / 2.0,
        "+3.50 pp\n高于全量基线",
        ha="left",
        va="center",
        fontsize=8.3,
        fontweight="bold",
        color="#9E1B2E",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFF3F5", edgecolor="#D87A86", lw=0.85),
        zorder=7,
    )

    ax2.set_title("(b) 五任务均值表现与全量弱监督基线对比", fontsize=12.0, fontweight="bold", pad=10)
    ax2.set_ylabel("Score (%)", fontsize=11.0, fontweight="bold", labelpad=6)
    ax2.set_xlabel("带标签开发集规模", fontsize=10.5, fontweight="bold", labelpad=6)
    ax2.set_xticks(X)
    ax2.set_xticklabels(X_LABELS, fontsize=10.2, fontweight="bold")
    ax2.set_xlim(-0.32, 3.35)
    ax2.set_ylim(78.5, 95.5)
    ax2.set_yticks([80, 82, 84, 86, 88, 90, 92, 94])
    ax2.tick_params(axis="y", labelsize=9.3)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(
        loc="lower right",
        ncol=1,
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#DCDCDC",
        fontsize=8.1,
        handlelength=2.0,
        borderpad=0.45,
        labelspacing=0.32,
    )

    fig.suptitle(
        "开发集规模敏感性分析（dev50 / dev100 / dev200 vs. Full dev）",
        fontsize=14.4,
        fontweight="bold",
        y=0.975,
    )
    plt.subplots_adjust(left=0.055, right=0.985, top=0.865, bottom=0.12, wspace=0.19)

    png_path = OUT_DIR / "dev_size_sensitivity.png"
    pdf_path = OUT_DIR / "dev_size_sensitivity.pdf"
    fig.savefig(png_path, dpi=300)
    fig.savefig(pdf_path)
    plt.close(fig)
    print(f"Saved: {png_path} & {pdf_path}")


if __name__ == "__main__":
    main()
