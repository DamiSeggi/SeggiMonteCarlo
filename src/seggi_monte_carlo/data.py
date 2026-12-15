import yfinance as yf
from pathlib import Path

def load_btc_data():
    ticker = yf.Ticker("BTC-USD")
    df = ticker.history(period="5y", interval="1d")  # last 5 years, daily

    df = df[["Close"]].reset_index()                  # date + closing price df
    df = df.sort_values("Date")
 
    out = Path("data/raw/btc_daily.csv")              # store data in /data/raw/btc_daily.csv
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    return df

if __name__ == "__main__":
    df = load_btc_data()
    print(f'Lines in the CSV: {len(df)}')
    print('CSV head:')
    print(df.head())
    