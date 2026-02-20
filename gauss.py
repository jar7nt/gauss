#!/usr/bin/env python3
"""Display a histogram of sample means in a Tkinter window."""

from __future__ import annotations

import argparse
import sys
import tkinter as tk
from typing import Sequence

import numpy as np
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


def build_figure(sample_means: np.ndarray, experiments: int, sample_size: int) -> Figure:
    figure = Figure(figsize=(7, 5), dpi=100)
    axis = figure.add_subplot(111)
    axis.hist(sample_means, bins=20, edgecolor="black")
    axis.set_xlim(0.0, 1.0)
    axis.set_title(
        "Histogram of Sample Means (experiments: "
        f"{experiments}, sample size: {sample_size})"
    )
    axis.set_xlabel("Sample mean")
    axis.set_ylabel("Frequency")
    figure.tight_layout()
    return figure


def run_app(experiments: int, sample_size: int) -> None:
    sample_means = generate_sample_means(experiments, sample_size)

    root = tk.Tk()
    root.title("Central Limit Theorem Demo")

    figure = build_figure(sample_means, experiments, sample_size)
    canvas = FigureCanvasTkAgg(figure, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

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
