import math
from pathlib import Path

import pandas as pd

CSV_PATH = Path("data/raw/btc_daily.csv")


def evaluate():

    df = pd.read_csv(CSV_PATH)  # load BTC daily prices CSV

    prices = df["Close"]  # closing prices only

    daily_returns = []
    for i in range(1, len(prices)):  # start at 1: first day has no yesterday
        todays_price = prices[i]
        yesterdays_price = prices[i - 1]
        log_return = math.log(todays_price / yesterdays_price)
        daily_returns.append(log_return)

    trend = sum(daily_returns) / len(daily_returns)  # mean log return per day

    squared_differences = []
    for daily_return in daily_returns:
        difference = daily_return - trend
        squared_differences.append(difference**2)  # distance from trend, squared

    variance = sum(squared_differences) / (
        len(daily_returns) - 1
    )  # average squared difference
    volatility = math.sqrt(
        variance
    )  # volatility per day: standard deviation of daily log returns

    return trend, volatility  # Return trend and volatility per day


if __name__ == "__main__":
    trend, volatility = evaluate()
    print("Daily Trend & Volatility over the last 5 years")
    print(f"Trend (per day): {trend} ({trend * 100} %)")
    print(f"Volatility (per day): {volatility} ({volatility * 100} %)")
