# Milestone 03

## Goal
Add animation controls to explore how the standard deviation depends on the number of experiments and sample size.

## Requirements
- Replace single `M` and `N` inputs with ranges.
- For both `M` and `N`, provide:
  - min value field,
  - max value field,
  - current value field,
  - a slider for the current value.
- Default ranges: 10..10000, but user can change them.
- Current values are initialized from CLI parameters.
- Add two animation buttons (one for `M`, one for `N`).
- Remove the `Перерисовать` button.
- Re-render on change of the current value (slider/input event).
- On animation, the histogram is re-rendered for each intermediate value across the chosen range.
- Use a frame count instead of fixed step size:
  - Default `frames = 50`.
  - Step size is computed from the range and number of frames.
  - Allow `frames` to be set via CLI (and optionally GUI).
- Add a second plot showing how sigma changes as the animated parameter changes.
- Place the sigma plot next to the histogram.
- Add CLI parameters for ranges:
  - `--experiments-min`, `--experiments-max`, `--sample-size-min`, `--sample-size-max`.
