import random

import pandas as pd

PREDICTION_HORIZON_DAYS = 30  # One month horizon
ITERATIONS = 200  # Simulation iterations


def iterate_once(start_price, trend, volatility):
    path = [start_price]
    price = start_price
    for _ in range(PREDICTION_HORIZON_DAYS):
        daily_return = random.gauss(
            trend, volatility
        )  # Random daily return around trend with volatility
        price = price * (1 + daily_return)
        path.append(price)
    return path, price


def run_simulation(start_price, trend, volatility):
    iterationsPath = []
    iterationsPrices = []

    for _ in range(ITERATIONS):
        path, price = iterate_once(start_price, trend, volatility)
        iterationsPath.append(path)
        iterationsPrices.append(price)
        # Add simulations to a list

    quantiles = pd.Series(iterationsPrices).quantile(
        [0.10, 0.25, 0.50, 0.75, 0.90]
    )  # Extract 10%-90% quantiles from simulation iterations
    return quantiles, iterationsPath


if __name__ == "__main__":
    from .data import load_btc_data
    from .stats import evaluate

    df, start_price = load_btc_data()
    trend, volatility = evaluate(df)
    quantiles, _ = run_simulation(start_price, trend, volatility)
    print("Quantiles from 200 BTC price simulations (30-day horizon):")
    print(quantiles)
