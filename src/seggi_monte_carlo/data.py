from pathlib import Path

import yfinance as yf

CSV_PATH = Path("data/raw/btc_daily.csv")


def load_btc_data():
    ticker = yf.Ticker("BTC-USD")
    df = ticker.history(period="5y", interval="1d")  # last 5 years, daily

    df = df[["Close"]].reset_index()  # date + closing price df
    df = df.sort_values("Date")

    out = Path(CSV_PATH)  # store data in /data/raw/btc_daily.csv
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)

    start_price = df["Close"].iloc[-1]  # Read latest price from CSV
    return df, start_price


if __name__ == "__main__":
    df, _ = load_btc_data()
    print(f"Lines in the CSV: {len(df)}")
    print("CSV head:")
    print(df.head())
