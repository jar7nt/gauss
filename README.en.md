# CLT Histogram Demo

A simple Python desktop app that demonstrates the Central Limit Theorem.
The script runs M experiments, each with a sample of size N, and shows a histogram of sample means.

The window lets you set ranges and current values for experiments and sample size. It also includes parameter animation and a sigma vs parameter plot.

## What this shows
This is a visual illustration of the Central Limit Theorem. We repeatedly take random values, compute their average, and then look at the distribution of those averages.

If the sample size is fixed and you increase the number of experiments, the bell curve becomes smoother — you see the true shape more clearly, but its width stays about the same.

If you increase the sample size, the averages become less spread out: the bell curve tightens into a narrow spike around the mean. That is the core idea of the CLT — averaging makes the distribution more normal and more concentrated.

## System requirements
- Python 3.x
- Dependencies from `requirements.txt`
- A working GUI (`tkinter`)

Linux note (Ubuntu/Debian): you may need the system package `python3-tk`.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python gauss.py
```

Parameters:
- `--experiments` — number of experiments (M)
- `--sample-size` — sample size (N)
- `--experiments-min`, `--experiments-max` — M range
- `--sample-size-min`, `--sample-size-max` — N range
- `--frames` — animation frame count

Example:
```bash
python gauss.py --experiments 200 --sample-size 50 --frames 60
```
