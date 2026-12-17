import matplotlib.pyplot as plt


def visualize_distribution(
    iterations, start_price
):  # Plot histogram of simulated prices
    plt.hist(iterations, bins=50, edgecolor="black")
    plt.axvline(
        start_price, color="red", linestyle="--", label=f"Start: ${start_price:,.0f}"
    )  # Mark current BTC start price
    plt.legend()  # Show legend for start price line
    plt.title("BTC Price Simulation (30 Days, 10,000 Runs)")
    plt.xlabel("Simulated BTC Price ($)")
    plt.ylabel("Frequency")
    plt.show()  # Display the plot window
