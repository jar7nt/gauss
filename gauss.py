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
DEFAULT_RANGE_MIN = 10
DEFAULT_RANGE_MAX = 10000
DEFAULT_FRAMES = 50
ANIMATION_DELAY_MS = 50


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
    parser.add_argument(
        "--experiments-min",
        type=int,
        default=DEFAULT_RANGE_MIN,
        help="Minimum experiments range value (default: %(default)s)",
    )
    parser.add_argument(
        "--experiments-max",
        type=int,
        default=DEFAULT_RANGE_MAX,
        help="Maximum experiments range value (default: %(default)s)",
    )
    parser.add_argument(
        "--sample-size-min",
        type=int,
        default=DEFAULT_RANGE_MIN,
        help="Minimum sample size range value (default: %(default)s)",
    )
    parser.add_argument(
        "--sample-size-max",
        type=int,
        default=DEFAULT_RANGE_MAX,
        help="Maximum sample size range value (default: %(default)s)",
    )
    parser.add_argument(
        "--frames",
        type=int,
        default=DEFAULT_FRAMES,
        help="Animation frame count (default: %(default)s)",
    )
    return parser.parse_args(argv)


def validate_positive_int(name: str, value: int) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value}")


def validate_range(name: str, min_value: int, max_value: int) -> None:
    if min_value > max_value:
        raise ValueError(f"{name} min must be <= {name} max")


def generate_sample_means(experiments: int, sample_size: int) -> np.ndarray:
    rng = np.random.default_rng()
    samples = rng.random((experiments, sample_size))
    return samples.mean(axis=1)


def build_figure() -> tuple[Figure, Axes, Axes, "Figure.text"]:
    figure = Figure(figsize=(10, 5), dpi=100)
    axis_hist = figure.add_subplot(121)
    axis_sigma = figure.add_subplot(122)
    stats_text = figure.text(0.01, 0.98, "", ha="left", va="top")
    return figure, axis_hist, axis_sigma, stats_text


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


def plot_sigma_series(
    axis: Axes,
    x_values: list[int],
    sigma_values: list[float],
    label: str,
    x_min: int,
    x_max: int,
    y_min: float,
    y_max: float,
) -> None:
    axis.clear()
    axis.plot(x_values, sigma_values, marker="o", linestyle="-")
    axis.set_title(f"Sigma vs {label}")
    axis.set_xlabel(label)
    axis.set_ylabel("Sample std of means")
    axis.set_xlim(x_min, x_max)
    axis.set_ylim(y_min, y_max)


def run_app(
    experiments: int,
    sample_size: int,
    experiments_min: int,
    experiments_max: int,
    sample_size_min: int,
    sample_size_max: int,
    frames: int,
) -> None:
    root = tk.Tk()
    root.title("Central Limit Theorem Demo")

    controls = tk.Frame(root, padx=10, pady=10)
    controls.pack(side=tk.TOP, fill=tk.X)
    controls.columnconfigure(0, weight=1)
    controls.columnconfigure(1, weight=1)

    experiments_var = tk.StringVar(value=str(experiments))
    sample_size_var = tk.StringVar(value=str(sample_size))
    experiments_min_var = tk.StringVar(value=str(experiments_min))
    experiments_max_var = tk.StringVar(value=str(experiments_max))
    sample_size_min_var = tk.StringVar(value=str(sample_size_min))
    sample_size_max_var = tk.StringVar(value=str(sample_size_max))

    experiments_frame = tk.LabelFrame(controls, text="Количество экспериментов")
    experiments_frame.grid(row=0, column=0, sticky="we", padx=(0, 10))
    experiments_frame.columnconfigure(6, weight=1)

    tk.Label(experiments_frame, text="Мин").grid(row=0, column=0, sticky="w")
    experiments_min_entry = tk.Entry(
        experiments_frame, textvariable=experiments_min_var, width=8
    )
    experiments_min_entry.grid(row=0, column=1, padx=(4, 10), sticky="w")
    tk.Label(experiments_frame, text="Макс").grid(row=0, column=2, sticky="w")
    experiments_max_entry = tk.Entry(
        experiments_frame, textvariable=experiments_max_var, width=8
    )
    experiments_max_entry.grid(row=0, column=3, padx=(4, 10), sticky="w")
    tk.Label(experiments_frame, text="Текущее").grid(row=0, column=4, sticky="w")
    experiments_entry = tk.Entry(
        experiments_frame, textvariable=experiments_var, width=8
    )
    experiments_entry.grid(row=0, column=5, padx=(4, 10), sticky="w")
    experiments_scale = tk.Scale(
        experiments_frame,
        from_=experiments_min,
        to=experiments_max,
        orient=tk.HORIZONTAL,
        showvalue=0,
    )
    experiments_scale.grid(row=0, column=6, sticky="we", padx=(4, 10))

    sample_size_frame = tk.LabelFrame(controls, text="Размер выборки")
    sample_size_frame.grid(row=0, column=1, sticky="we")
    sample_size_frame.columnconfigure(6, weight=1)

    tk.Label(sample_size_frame, text="Мин").grid(row=0, column=0, sticky="w")
    sample_size_min_entry = tk.Entry(
        sample_size_frame, textvariable=sample_size_min_var, width=8
    )
    sample_size_min_entry.grid(row=0, column=1, padx=(4, 10), sticky="w")
    tk.Label(sample_size_frame, text="Макс").grid(row=0, column=2, sticky="w")
    sample_size_max_entry = tk.Entry(
        sample_size_frame, textvariable=sample_size_max_var, width=8
    )
    sample_size_max_entry.grid(row=0, column=3, padx=(4, 10), sticky="w")
    tk.Label(sample_size_frame, text="Текущее").grid(row=0, column=4, sticky="w")
    sample_size_entry = tk.Entry(
        sample_size_frame, textvariable=sample_size_var, width=8
    )
    sample_size_entry.grid(row=0, column=5, padx=(4, 10), sticky="w")
    sample_size_scale = tk.Scale(
        sample_size_frame,
        from_=sample_size_min,
        to=sample_size_max,
        orient=tk.HORIZONTAL,
        showvalue=0,
    )
    sample_size_scale.grid(row=0, column=6, sticky="we", padx=(4, 10))

    animation_frame = tk.Frame(root, padx=10, pady=0)
    animation_frame.pack(side=tk.TOP, fill=tk.X)
    animate_m_button = tk.Button(animation_frame, text="Анимация (эксперименты)")
    animate_m_button.pack(side=tk.LEFT, padx=(0, 10))
    animate_n_button = tk.Button(animation_frame, text="Анимация (выборка)")
    animate_n_button.pack(side=tk.LEFT)

    figure, axis_hist, axis_sigma, stats_text = build_figure()
    canvas = FigureCanvasTkAgg(figure, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    sigma_x: list[int] = []
    sigma_y: list[float] = []
    last_label = "M"
    is_updating = False
    is_animating = False

    def parse_int(var: tk.StringVar, name: str) -> int:
        try:
            value = int(var.get())
        except ValueError as exc:
            raise ValueError(f"{name} must be an integer") from exc
        validate_positive_int(name, value)
        return value

    def update_range(
        min_var: tk.StringVar,
        max_var: tk.StringVar,
        current_var: tk.StringVar,
        scale: tk.Scale,
        label: str,
    ) -> None:
        nonlocal is_updating
        min_value = parse_int(min_var, f"{label} min")
        max_value = parse_int(max_var, f"{label} max")
        validate_range(label, min_value, max_value)
        scale.config(from_=min_value, to=max_value)
        current_value = parse_int(current_var, f"{label} current")
        if current_value < min_value or current_value > max_value:
            current_value = max(min_value, min(max_value, current_value))
            current_var.set(str(current_value))
        is_updating = True
        scale.set(current_value)
        is_updating = False

    def redraw(current_label: str, record_point: bool) -> None:
        nonlocal last_label
        try:
            update_range(
                experiments_min_var,
                experiments_max_var,
                experiments_var,
                experiments_scale,
                "M",
            )
            update_range(
                sample_size_min_var,
                sample_size_max_var,
                sample_size_var,
                sample_size_scale,
                "N",
            )
            current_experiments = parse_int(experiments_var, "M current")
            current_sample_size = parse_int(sample_size_var, "N current")
            current_m_min = parse_int(experiments_min_var, "M min")
            current_m_max = parse_int(experiments_max_var, "M max")
            current_n_min = parse_int(sample_size_min_var, "N min")
            current_n_max = parse_int(sample_size_max_var, "N max")
        except ValueError as exc:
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
        plot_histogram(axis_hist, sample_means, current_experiments, current_sample_size)

        last_label = current_label
        x_value = current_experiments if current_label == "M" else current_sample_size
        if record_point:
            sigma_x.append(x_value)
            sigma_y.append(sample_std)
        elif not is_animating:
            sigma_x[:] = [x_value]
            sigma_y[:] = [sample_std]
        if last_label == "M":
            x_min, x_max = current_m_min, current_m_max
            y_min = 0.0
            y_max = (1.0 / (12.0 * current_sample_size) ** 0.5) * 1.5
            label_text = "Количество экспериментов"
        else:
            x_min, x_max = current_n_min, current_n_max
            y_min = 0.0
            y_max = 1.0 / (12.0 * current_n_min) ** 0.5
            label_text = "Размер выборки"
        plot_sigma_series(
            axis_sigma,
            sigma_x,
            sigma_y,
            label_text,
            x_min,
            x_max,
            y_min,
            y_max,
        )

        figure.tight_layout(rect=(0, 0, 1, 0.92))
        canvas.draw()

    def on_current_commit(label: str) -> None:
        redraw(label, record_point=False)

    def on_scale_change(label: str, value: str) -> None:
        nonlocal is_updating
        if is_updating or is_animating:
            return
        if label == "M":
            experiments_var.set(value)
        else:
            sample_size_var.set(value)
        redraw(label, record_point=False)

    def bind_entry(entry: tk.Entry, label: str) -> None:
        entry.bind("<Return>", lambda _event: on_current_commit(label))
        entry.bind("<FocusOut>", lambda _event: on_current_commit(label))

    def bind_range_entry(entry: tk.Entry, label: str) -> None:
        entry.bind("<Return>", lambda _event: on_current_commit(label))
        entry.bind("<FocusOut>", lambda _event: on_current_commit(label))

    bind_entry(experiments_entry, "M")
    bind_entry(sample_size_entry, "N")
    bind_range_entry(experiments_min_entry, "M")
    bind_range_entry(experiments_max_entry, "M")
    bind_range_entry(sample_size_min_entry, "N")
    bind_range_entry(sample_size_max_entry, "N")

    experiments_scale.configure(command=lambda value: on_scale_change("M", value))
    sample_size_scale.configure(command=lambda value: on_scale_change("N", value))

    def animate_parameter(label: str) -> None:
        nonlocal is_animating, is_updating
        if is_animating:
            return
        try:
            if label == "M":
                min_value = parse_int(experiments_min_var, "M min")
                max_value = parse_int(experiments_max_var, "M max")
            else:
                min_value = parse_int(sample_size_min_var, "N min")
                max_value = parse_int(sample_size_max_var, "N max")
            validate_range(label, min_value, max_value)
            validate_positive_int("frames", frames)
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc))
            return

        sigma_x.clear()
        sigma_y.clear()
        values = np.linspace(min_value, max_value, frames)
        values = [int(round(v)) for v in values]
        values = [v for i, v in enumerate(values) if i == 0 or v != values[i - 1]]

        is_animating = True
        animate_m_button.config(state=tk.DISABLED)
        animate_n_button.config(state=tk.DISABLED)

        def step(index: int) -> None:
            nonlocal is_animating, is_updating
            if index >= len(values):
                is_animating = False
                animate_m_button.config(state=tk.NORMAL)
                animate_n_button.config(state=tk.NORMAL)
                return
            value = values[index]
            is_updating = True
            if label == "M":
                experiments_var.set(str(value))
                experiments_scale.set(value)
            else:
                sample_size_var.set(str(value))
                sample_size_scale.set(value)
            is_updating = False
            redraw(label, record_point=True)
            root.after(ANIMATION_DELAY_MS, lambda: step(index + 1))

        step(0)

    animate_m_button.config(command=lambda: animate_parameter("M"))
    animate_n_button.config(command=lambda: animate_parameter("N"))

    redraw("M", record_point=False)
    root.mainloop()


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        validate_positive_int("experiments", args.experiments)
        validate_positive_int("sample_size", args.sample_size)
        validate_positive_int("experiments_min", args.experiments_min)
        validate_positive_int("experiments_max", args.experiments_max)
        validate_positive_int("sample_size_min", args.sample_size_min)
        validate_positive_int("sample_size_max", args.sample_size_max)
        validate_positive_int("frames", args.frames)
        validate_range("M", args.experiments_min, args.experiments_max)
        validate_range("N", args.sample_size_min, args.sample_size_max)
        if not (args.experiments_min <= args.experiments <= args.experiments_max):
            raise ValueError("experiments must be within experiments range")
        if not (args.sample_size_min <= args.sample_size <= args.sample_size_max):
            raise ValueError("sample_size must be within sample size range")
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    run_app(
        args.experiments,
        args.sample_size,
        args.experiments_min,
        args.experiments_max,
        args.sample_size_min,
        args.sample_size_max,
        args.frames,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
