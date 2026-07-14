import matplotlib.pyplot as plt


def plot_time_series(ts):
    """
    Plot weekly sales over time.
    """

    plt.figure(figsize=(15, 6))

    plt.plot(
        ts["Date"],
        ts["Weekly_Sales"],
        linewidth=2,
        color="royalblue"
    )

    plt.title("Weekly Walmart Sales")

    plt.xlabel("Date")

    plt.ylabel("Weekly Sales")

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.show()