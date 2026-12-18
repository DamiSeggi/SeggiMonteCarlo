# SeggiMonteCarlo

A Bitcoin (BTC-USD) 30-day price simulation application using the Monte Carlo method.
Fetches historical market data, calculates daily trend and volatility, simulates 200 possible price paths, and visualizes the results.


## What does the project do?

This project demonstrates how to model and simulate future asset prices based on historical daily log returns.

**The Flow:**

1. `data.py` fetches the last 5 years of daily BTC-USD prices via Yahoo Finance (`yfinance`) and saves them to CSV
2. `stats.py` calculates the daily trend (mean log return) and daily volatility (standard deviation)
3. `simulation.py` runs 200 Monte Carlo simulations over a 30-day horizon and computes price quantiles (10%, 25%, 50%, 75%, 90%)
4. `plot.py` visualizes the simulated price paths with `matplotlib`


## Technology

**Core:**
- Python 3.14+ & Poetry
- `yfinance` (Historical BTC-USD market data)
- `pandas` (`DataFrame` data handling & quantile calculation)
- `matplotlib` (Price path visualization)

**Code Quality & CI:**
- `ruff` (Linting & formatting)
- CI Pipeline with GitHub Actions


## Architecture

```text
src/seggi_monte_carlo/
├── main.py         # Entrypoint connecting data, stats, simulation & plot
├── data.py         # Fetches 5y BTC-USD history via yfinance → CSV
├── stats.py        # Computes daily log returns, trend & volatility
├── simulation.py   # Runs 200 30-day Monte Carlo paths & quantiles
└── plot.py         # Plots simulated price paths with matplotlib
```


## Installation

### 1. Clone Repository

```bash
git clone https://github.com/DamiSeggi/SeggiMonteCarlo.git
cd SeggiMonteCarlo
```

### 2. Install Dependencies

```bash
poetry install
```

### 3. Run Simulation

```bash
poetry run python -m seggi_monte_carlo.main
```


## What I got better at / What I learned

- Fetching and processing financial time-series data with `yfinance` and `pandas`
- Calculating daily log returns, trend, and volatility
- Implementing a Monte Carlo simulation with `random.gauss`
- Computing and interpreting price quantiles (10%–90%)
- Visualizing simulation paths with `matplotlib`
- Structuring a clean, modular Python package with Poetry
- Automating linting and formatting checks with `ruff` and GitHub Actions


## Preview

From 18.12.26 - 200 iterations

<img src="preview.png" width="600"/>
