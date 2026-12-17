from .analysis import analyse
from .data import load_btc_data


def main():
    load_btc_data()  # Fetch and save latest BTC daily prices
    print(analyse())  # Run Monte Carlo simulation and print quantiles


if __name__ == "__main__":
    main()
