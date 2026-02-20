# Milestone 02

## Goal
Add GUI inputs for `M` and `N` in the application window.

## Requirements
- Input fields are placed at the top of the window.
- Initial values are taken from CLI parameters.
- The histogram is rendered immediately on startup.
- A button triggers re-rendering of the histogram using current input values.
- Button label: `Перерисовать`.
- Under the input fields, show a single stats line with four values:
  - Theoretical mean.
  - Sample mean.
  - Theoretical standard deviation.
  - Sample standard deviation.
- Use mathematical notation as in LaTeX for labels.
- Use `U(0,1)` as the base distribution.
- Formulas:
  - `E[\\bar{X}] = 1/2`
  - `\\sigma_{\\bar{X}} = 1/\\sqrt{12N}`
  - `\\bar{x} = (1/M) * \\sum_{i=1}^{M} \\bar{x}_i`
  - `s = \\sqrt{(1/(M-1)) * \\sum_{i=1}^{M} (\\bar{x}_i - \\bar{x})^2}`
