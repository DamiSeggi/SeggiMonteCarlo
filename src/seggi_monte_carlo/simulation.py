import random

import pandas as pd

PREDICTION_HORIZON_DAYS = 30  # One month horizon


def iterate_once(start_price, trend, volatility):
    price = start_price
    for _ in range(PREDICTION_HORIZON_DAYS):
        daily_return = random.gauss(
            trend, volatility
        )  # Random daily return around trend with volatility
        price = price * (1 + daily_return)
    return price


def run_simulation(start_price, trend, volatility):
    iterations = []

    for _ in range(10_000):
        iterations.append(
            iterate_once(start_price, trend, volatility)
        )  # Add simulations to a list

    quantiles = pd.Series(iterations).quantile(
        [0.10, 0.25, 0.50, 0.75, 0.90]
    )  # Extract 10%-90% quantiles from simulation iterations
    return quantiles, iterations


if __name__ == "__main__":
    from .data import load_btc_data
    from .stats import evaluate

    df, start_price = load_btc_data()
    trend, volatility = evaluate(df)
    quantiles, _ = run_simulation(start_price, trend, volatility)
    print("Quantiles from 10,000 BTC price simulations (30-day horizon):")
    print(quantiles)
