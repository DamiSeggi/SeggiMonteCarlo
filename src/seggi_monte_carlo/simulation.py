import random
from pathlib import Path

import pandas as pd

from .stats import evaluate

CSV_PATH = Path("data/raw/btc_daily.csv")
PREDICTION_HORIZON_DAYS = 30  # One month horizon

trend, volatility = evaluate()
start_price = pd.read_csv(CSV_PATH)["Close"].iloc[0]  # Read latest price from CSV


def simulate():
    price = start_price
    for _ in range(PREDICTION_HORIZON_DAYS):
        daily_return = random.gauss(
            trend, volatility
        )  # Random daily return around trend with volatility
        price = price * (1 + daily_return)
    return price


if __name__ == "__main__":
    print(f"Predicted BTC Price in one month: {simulate()}")
