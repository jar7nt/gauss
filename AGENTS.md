# Project Requirements (Tkinter Implementation)

## Overview
Build a Python desktop application that demonstrates the Central Limit Theorem.
The project is implemented in stages defined by `MILESTONE_xx.md` files authored by the user.

## Core Requirements
- Language: Python.
- GUI: `tkinter` (simple, standard library).
- Virtual environment: use `venv` for dependencies.
- User inputs: `N` (sample size), `M` (number of experiments).
- Action: a button labeled `Сформировать` triggers simulation and renders a histogram of sample means.
- Output: histogram of the distribution of means.
- Expected behavior: as `N` increases, histogram shape approaches a normal distribution.

## Implementation Notes
- Use `numpy` for random sampling and numeric operations.
- Use `matplotlib` for plotting; embed the figure into `tkinter`.
- Keep the GUI minimal and clear; inputs should validate that `N` and `M` are positive integers.
- Code must be human-readable and pass all reasonable linter checks.

## Milestone Workflow
- Follow the currently active `MILESTONE_xx.md` as the source of truth for each stage.
- If a milestone conflicts with this file, ask the user to clarify.
- Only implement the scope defined by the current milestone.

## Context Files
- `SPEC.md` defines the goal, inputs, output, and expected phenomenon.
- `MILESTONE_xx.md` will define staged implementation steps (provided by the user).
