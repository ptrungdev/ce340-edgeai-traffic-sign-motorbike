"""Generate 300 DPI Week 8 figures from verified PR #29/#30 summary CSV.

Outputs:
- 06_reports_slides/figures/fig_week8_roi_clean_vs_full.png
- 06_reports_slides/figures/fig_week8_yolo_weather.png
"""

from __future__ import annotations

import csv
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


REPO_ROOT = Path(__file__).resolve().parent.parent
SUMMARY_CSV = (
    REPO_ROOT
    / "03_models_benchmark"
    / "comparison"
    / "issue25_clean_weather"
    / "summary.csv"
)
FIGURES_DIR = REPO_ROOT / "06_reports_slides" / "figures"

NAVY = "#103A7E"
BLUE = "#1565C0"
BLUE_LIGHT = "#5C9CE6"
ORANGE = "#EF6C00"
ORANGE_LIGHT = "#F9A825"
GREEN = "#2E7D32"
RED = "#C62828"


def load_summary(path: Path) -> dict[tuple[str, str, str], dict[str, float]]:
    rows: dict[tuple[str, str, str], dict[str, float]] = {}
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            key = (row["model"], row["split"], row["subset"])
            rows[key] = {
                "samples": float(row["samples"]),
                "value": float(row["value"]) * 100.0,
                "macro_f1": float(row["macro_f1"]) * 100.0,
            }
    return rows


def setup_matplotlib() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.edgecolor": "#B0B8C1",
            "axes.linewidth": 0.9,
        }
    )


def style_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, color="#BDBDBD")
    ax.set_axisbelow(True)


def annotate_bars(ax: plt.Axes, bars, fmt: str = "{:.1f}%", fontsize: float = 8.5) -> None:
    for bar in bars:
        h = bar.get_height()
        ax.annotate(
            fmt.format(h),
            xy=(bar.get_x() + bar.get_width() / 2.0, h),
            xytext=(0, 3.5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=fontsize,
            fontweight="bold",
            color="#1F2933",
            zorder=6,
            bbox=dict(boxstyle="square,pad=0.08", facecolor="white", edgecolor="none", alpha=0.85),
        )


def plot_roi_clean_vs_full(data: dict[tuple[str, str, str], dict[str, float]], out_path: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 5.6), sharey=True)
    fig.patch.set_facecolor("white")

    panels = [
        (
            axes[0],
            "val",
            "Validation (đầy đủ 1.221 vs sạch 332 crop, 9 lớp)",
            "ΔMacro-F1: FP32 −14,04 pp | INT8 −13,23 pp  •  Khớp argmax sạch: 93,67%",
            "Macro-F1\n(cùng 9 lớp)",
        ),
        (
            axes[1],
            "test",
            "Test — ưu tiên đọc (đầy đủ 602 vs sạch 235 crop, 7 lớp)",
            "ΔMacro-F1: FP32 −7,48 pp | INT8 −7,19 pp  •  Khớp argmax sạch: 91,91%",
            "Macro-F1\n(cùng 7 lớp)",
        ),
    ]

    x = np.arange(2)
    width = 0.19
    offsets = [-1.5 * width, -0.5 * width, 0.5 * width, 1.5 * width]
    series_cfg = [
        ("FP32 — Tập đầy đủ (có rò rỉ)", BLUE, None),
        ("FP32 — Tập sạch (PR #29)", BLUE_LIGHT, "//"),
        ("INT8 — Tập đầy đủ (CSV)", ORANGE, None),
        ("INT8 — Tập sạch (CSV)", ORANGE_LIGHT, "//"),
    ]

    for idx, (ax, split, subtitle, note_text, f1_label) in enumerate(panels):
        style_axis(ax)

        vals_by_series = [
            [
                data[("roi_fp32", split, "full")]["value"],
                data[("roi_fp32", split, "full_same_classes")]["macro_f1"],
            ],
            [
                data[("roi_fp32", split, "clean")]["value"],
                data[("roi_fp32", split, "clean")]["macro_f1"],
            ],
            [
                data[("roi_int8", split, "full")]["value"],
                data[("roi_int8", split, "full_same_classes")]["macro_f1"],
            ],
            [
                data[("roi_int8", split, "clean")]["value"],
                data[("roi_int8", split, "clean")]["macro_f1"],
            ],
        ]

        ax.axhline(
            85.0,
            color=RED,
            linestyle="--",
            linewidth=1.5,
            zorder=2,
            label="Mục tiêu ROI Classifier (85%)",
        )

        for s_idx, ((label, color, hatch), vals) in enumerate(zip(series_cfg, vals_by_series)):
            bars = ax.bar(
                x + offsets[s_idx],
                vals,
                width=width,
                color=color,
                edgecolor="white" if hatch is None else "#263238",
                linewidth=0.7,
                hatch=hatch,
                zorder=3,
                label=label,
            )
            annotate_bars(ax, bars, fmt="{:.1f}%", fontsize=8.4)

        ax.set_title(subtitle, fontsize=10.3, fontweight="bold", color="#1F2933", pad=10)
        ax.set_xticks(x)
        ax.set_xticklabels(["Top-1 Accuracy\n(%)", f1_label], fontsize=10, fontweight="bold")
        ax.set_ylim(0, 114)
        ax.set_yticks(np.arange(0, 101, 20))
        if idx == 0:
            ax.set_ylabel("Giá trị (%)", fontsize=10.5, fontweight="bold")

        ax.text(
            0.5,
            0.96,
            note_text,
            transform=ax.transAxes,
            ha="center",
            va="top",
            fontsize=8.2,
            fontweight="bold",
            color="#1E3A5F",
            zorder=7,
            bbox=dict(
                boxstyle="round,pad=0.32",
                facecolor="#F1F5F9",
                edgecolor="#CBD5E1",
                linewidth=0.8,
            ),
        )

    handles, labels = axes[0].get_legend_handles_labels()
    # Place the target dashed line last for balanced 3+2 legend
    handles = handles[1:] + handles[:1]
    labels = labels[1:] + labels[:1]

    fig.suptitle(
        "ROI Classifier 11 lớp (MobileNetV2 α=0,50, 128×128): Tập đầy đủ vs Tập sạch (Issue #25 B)",
        fontsize=12.6,
        fontweight="bold",
        color=NAVY,
        y=0.975,
    )
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.915),
        ncol=3,
        frameon=True,
        facecolor="white",
        edgecolor="#CFD8DC",
        fontsize=8.8,
    )
    fig.text(
        0.5,
        0.014,
        "Nguồn: 4 tệp CSV dự đoán đóng băng (commit 1817477) kết hợp clean_val/clean_test (PR #29, PR #30); đánh giá trên crop sẵn, giữ argmax thuần.",
        ha="center",
        fontsize=8.2,
        style="italic",
        color="#475569",
    )

    plt.tight_layout(rect=(0.01, 0.04, 0.99, 0.79))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)


def plot_yolo_weather(data: dict[tuple[str, str, str], dict[str, float]], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(11.8, 5.4))
    fig.patch.set_facecolor("white")
    style_axis(ax)

    scenarios = [
        ("yolo", "Clean\n(ảnh gốc test v3)"),
        ("yolo_night", "Night\n(ban đêm)"),
        ("yolo_rain", "Rain\n(mưa)"),
        ("yolo_occlusion", "Occlusion\n(che khuất)"),
        ("yolo_motion_blur", "Motion blur\n(mờ chuyển động)"),
    ]

    full_10 = [data[(k, "test", "full")]["value"] for k, _ in scenarios]
    full_6 = [data[(k, "test", "full_same_classes")]["value"] for k, _ in scenarios]
    clean_6 = [data[(k, "test", "clean")]["value"] for k, _ in scenarios]
    labels = [lbl for _, lbl in scenarios]

    x = np.arange(len(scenarios))
    width = 0.25

    ax.axhline(
        75.0,
        color=RED,
        linestyle="--",
        linewidth=1.6,
        zorder=2,
        label="Mục tiêu mAP@0.5 toàn khung 10 lớp (75%)",
    )

    b1 = ax.bar(
        x - width,
        full_10,
        width=width,
        color=BLUE,
        edgecolor="white",
        linewidth=0.7,
        zorder=3,
        label="Test đầy đủ — 10 lớp (327 ảnh)",
    )
    b2 = ax.bar(
        x,
        full_6,
        width=width,
        color=GREEN,
        edgecolor="white",
        linewidth=0.7,
        zorder=3,
        label="Test đầy đủ — cùng 6 lớp sạch (327 ảnh)",
    )
    b3 = ax.bar(
        x + width,
        clean_6,
        width=width,
        color=ORANGE,
        edgecolor="white",
        linewidth=0.7,
        zorder=3,
        label="Test sạch — 6 lớp có mẫu (149 ảnh, PR #29)",
    )

    annotate_bars(ax, b1, fmt="{:.1f}%", fontsize=8.6)
    annotate_bars(ax, b2, fmt="{:.1f}%", fontsize=8.6)
    annotate_bars(ax, b3, fmt="{:.1f}%", fontsize=8.6)

    ax.set_title(
        "YOLOv8n VR-TSD (640×640, epoch 17): Test chuẩn vs 4 kịch bản thời tiết tổng hợp (PR #30)",
        fontsize=12.5,
        fontweight="bold",
        color=NAVY,
        pad=14,
    )
    ax.set_ylabel("mAP@0.5 (%)", fontsize=10.5, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.8, fontweight="bold")
    ax.set_ylim(0, 108)
    ax.set_yticks(np.arange(0, 101, 20))
    ax.legend(
        loc="upper right",
        ncol=2,
        frameon=True,
        facecolor="white",
        edgecolor="#CFD8DC",
        fontsize=8.8,
    )

    fig.text(
        0.5,
        0.015,
        "Ngưỡng conf = 0,531 từ val; thời tiết in-memory (seed 42). Rain đã chạy lại đúng RGB ngày 17/12. Test sạch chỉ có 6/10 lớp; 83,1% không chứng minh đạt ≥75% đủ 10 lớp.",
        ha="center",
        fontsize=8.0,
        style="italic",
        color="#475569",
    )

    plt.tight_layout(rect=(0.01, 0.045, 0.99, 0.98))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)


def main() -> None:
    setup_matplotlib()
    data = load_summary(SUMMARY_CSV)
    roi_out = FIGURES_DIR / "fig_week8_roi_clean_vs_full.png"
    yolo_out = FIGURES_DIR / "fig_week8_yolo_weather.png"
    plot_roi_clean_vs_full(data, roi_out)
    plot_yolo_weather(data, yolo_out)
    print(f"Generated: {roi_out}")
    print(f"Generated: {yolo_out}")


if __name__ == "__main__":
    main()
