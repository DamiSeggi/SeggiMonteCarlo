import matplotlib.pyplot as plt


def visualize_distribution(
    iterations, start_price
):  # Plot simulated BTC price paths over 30 days
    for path in iterations[:200]:
        plt.plot(path, alpha=0.5)

    plt.title(f"BTC Price Simulation (30 Days | Start: ${start_price:,.0f})")
    plt.xlabel("Days")
    plt.ylabel("BTC Price ($)")
    plt.show()
