# CLT Histogram Demo

A simple Python desktop app that demonstrates the Central Limit Theorem.
The script runs M experiments, each with a sample of size N, and shows a histogram of sample means.

The window now lets you interactively set the sample size and number of experiments, and the plot displays key statistics (theoretical and sample values).

## Requirements
- Python 3.x
- Dependencies from `requirements.txt`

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

Example:
```bash
python gauss.py --experiments 200 --sample-size 50
```
