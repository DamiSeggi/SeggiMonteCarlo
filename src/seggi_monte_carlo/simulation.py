from .stats import evaluate
from pathlib import Path
import pandas as pd
import random

CSV_PATH = Path("data/raw/btc_daily.csv")
PREDICTION_HORIZON_DAYS = 30  # One month horizon

trend, volatility = evaluate()
startPrice = pd.read_csv(CSV_PATH)["Close"].iloc[0]  # Read latest price from CSV

def simulate():
    price = startPrice
    for _ in range(PREDICTION_HORIZON_DAYS):
        dailyReturn = random.gauss(trend, volatility)  # Random daily return around trend with volatility
        price = price * (1 + dailyReturn) 
    return price

if __name__ == "__main__":
    print(f'Predicted BTC Price in one month: {simulate()}')

    

