import pandas as pd

from .simulation import simulate


def analyse():
    iterations = []

    for _ in range(10_000):
        iterations.append(simulate())  # Add simulations to a list

    quantiles = pd.Series(iterations).quantile(
        [0.10, 0.25, 0.50, 0.75, 0.90]
    )  # Extract 10%-90% quantiles from simulation iterations
    return quantiles


if __name__ == "__main__":
    print("Quantiles from 10,000 BTC price simulations (30-day horizon):")
    print(analyse())
