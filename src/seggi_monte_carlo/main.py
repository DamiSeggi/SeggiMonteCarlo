from .data import load_btc_data
from .plot import visualize_distribution
from .simulation import run_simulation
from .stats import evaluate


def main():
    df, start_price = load_btc_data()  # Fetch and save latest BTC daily prices
    trend, volatility = evaluate(df)  # Calculate daily trend and volatility from prices
    quantiles, iterations = run_simulation(
        start_price, trend, volatility
    )  # Run Monte Carlo simulation and compute quantiles
    visualize_distribution(iterations, start_price)  # Visualize distribution via plot
    print(quantiles)


if __name__ == "__main__":
    main()
