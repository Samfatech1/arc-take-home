import os
import matplotlib.pyplot as plt


class Visualizer:

    def __init__(self, results, timeframe):

        self.df = results.copy()

        self.timeframe = timeframe

        os.makedirs("outputs", exist_ok=True)

    def plot_price_and_signals(self):

        plt.figure(figsize=(15, 7))

        plt.plot(
            self.df["open_time"],
            self.df["close"],
            label="BTC Price",
            linewidth=1,
            color="black",
        )

        plt.plot(
            self.df["open_time"],
            self.df["fast_ma"],
            label="20 MA",
            linewidth=1.2,
        )

        plt.plot(
            self.df["open_time"],
            self.df["slow_ma"],
            label="50 MA",
            linewidth=1.2,
        )

        buys = self.df[self.df["buy_signal"]]

        sells = self.df[self.df["sell_signal"]]

        plt.scatter(
            buys["open_time"],
            buys["close"],
            marker="^",
            s=80,
            label="Buy",
        )

        plt.scatter(
            sells["open_time"],
            sells["close"],
            marker="v",
            s=80,
            label="Sell",
        )

        plt.title("Moving Average Crossover Strategy")

        plt.xlabel("Date")

        plt.ylabel("BTC Price")

        plt.legend()

        plt.tight_layout()

        plt.savefig(
            f"outputs/price_signals_{self.timeframe}.png"
        )

        plt.close()

    def plot_equity_curve(self):

        plt.figure(figsize=(15, 7))

        plt.plot(
            self.df["open_time"],
            self.df["strategy_equity"],
            label="Strategy",
            linewidth=2,
        )

        plt.plot(
            self.df["open_time"],
            self.df["buy_hold_equity"],
            label="Buy & Hold",
            linewidth=2,
        )

        plt.title("Portfolio Equity Curve")

        plt.xlabel("Date")

        plt.ylabel("Portfolio Value ($)")

        plt.legend()

        plt.tight_layout()

        plt.savefig(
            f"outputs/equity_curve_{self.timeframe}.png"
        )

        plt.close()

    def plot_drawdown(self):

        drawdown = self.df["drawdown"] * 100

        plt.figure(figsize=(15, 5))

        plt.fill_between(
            self.df["open_time"],
            drawdown,
            0,
            alpha=0.5,
        )

        plt.title("Strategy Drawdown")

        plt.ylabel("Drawdown (%)")

        plt.tight_layout()

        plt.savefig(
            f"outputs/drawdown_{self.timeframe}.png"
        )

        plt.close()

    def plot_trade_distribution(self, trade_log):

        plt.figure(figsize=(10, 6))

        plt.hist(
            trade_log["Return (%)"],
            bins=20,
        )

        plt.title("Trade Return Distribution")

        plt.xlabel("Return (%)")

        plt.ylabel("Frequency")

        plt.tight_layout()

        plt.savefig(
            f"outputs/trade_distribution_{self.timeframe}.png"
        )
        
        plt.close()

    def generate_all(self, trade_log):

        self.plot_price_and_signals()

        self.plot_equity_curve()

        self.plot_drawdown()

        self.plot_trade_distribution(trade_log)