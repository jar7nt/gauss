#!/usr/bin/env python3
"""Display a histogram of sample means in a Tkinter window."""

from __future__ import annotations

import argparse
import sys
import tkinter as tk
from tkinter import messagebox
from typing import Sequence

import numpy as np
from matplotlib.axes import Axes
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

DEFAULT_EXPERIMENTS = 100
DEFAULT_SAMPLE_SIZE = 100


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Show a histogram of sample means (CLT demo)."
    )
    parser.add_argument(
        "--experiments",
        type=int,
        default=DEFAULT_EXPERIMENTS,
        help="Number of experiments (default: %(default)s)",
    )
    parser.add_argument(
        "--sample-size",
        type=int,
        default=DEFAULT_SAMPLE_SIZE,
        help="Sample size per experiment (default: %(default)s)",
    )
    return parser.parse_args(argv)


def validate_positive_int(name: str, value: int) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value}")


def generate_sample_means(experiments: int, sample_size: int) -> np.ndarray:
    rng = np.random.default_rng()
    samples = rng.random((experiments, sample_size))
    return samples.mean(axis=1)


def build_figure() -> tuple[Figure, Axes, "Figure.text"]:
    figure = Figure(figsize=(7, 5), dpi=100)
    axis = figure.add_subplot(111)
    stats_text = figure.text(0.01, 0.98, "", ha="left", va="top")
    return figure, axis, stats_text


def plot_histogram(
    axis: Axes,
    sample_means: np.ndarray,
    experiments: int,
    sample_size: int,
) -> None:
    axis.clear()
    axis.hist(sample_means, bins=20, edgecolor="black")
    axis.set_xlim(0.0, 1.0)
    axis.set_title(
        "Histogram of Sample Means (experiments: "
        f"{experiments}, sample size: {sample_size})"
    )
    axis.set_xlabel("Sample mean")
    axis.set_ylabel("Frequency")


def run_app(experiments: int, sample_size: int) -> None:
    root = tk.Tk()
    root.title("Central Limit Theorem Demo")

    controls = tk.Frame(root, padx=10, pady=10)
    controls.pack(side=tk.TOP, fill=tk.X)

    experiments_var = tk.StringVar(value=str(experiments))
    sample_size_var = tk.StringVar(value=str(sample_size))
    tk.Label(controls, text="M (experiments):").pack(side=tk.LEFT)
    tk.Entry(controls, textvariable=experiments_var, width=8).pack(
        side=tk.LEFT, padx=(4, 12)
    )
    tk.Label(controls, text="N (sample size):").pack(side=tk.LEFT)
    tk.Entry(controls, textvariable=sample_size_var, width=8).pack(
        side=tk.LEFT, padx=(4, 12)
    )

    figure, axis, stats_text = build_figure()
    canvas = FigureCanvasTkAgg(figure, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def redraw() -> None:
        try:
            current_experiments = int(experiments_var.get())
            current_sample_size = int(sample_size_var.get())
            validate_positive_int("experiments", current_experiments)
            validate_positive_int("sample_size", current_sample_size)
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Invalid input", str(exc))
            return

        sample_means = generate_sample_means(current_experiments, current_sample_size)
        theoretical_mean = 0.5
        theoretical_std = 1.0 / (12.0 * current_sample_size) ** 0.5
        sample_mean = float(np.mean(sample_means))
        sample_std = float(np.std(sample_means, ddof=1))

        stats_text.set_text(
            r"$E[\bar{X}] = "
            f"{theoretical_mean:.4f}$    "
            r"$\bar{x} = "
            f"{sample_mean:.4f}$    "
            r"$\sigma_{\bar{X}} = "
            f"{theoretical_std:.4f}$    "
            r"$s = "
            f"{sample_std:.4f}$"
        )
        plot_histogram(axis, sample_means, current_experiments, current_sample_size)
        figure.tight_layout(rect=(0, 0, 1, 0.95))
        canvas.draw()

    tk.Button(controls, text="Перерисовать", command=redraw).pack(side=tk.LEFT)

    redraw()
    root.mainloop()


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        validate_positive_int("experiments", args.experiments)
        validate_positive_int("sample_size", args.sample_size)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    run_app(args.experiments, args.sample_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
