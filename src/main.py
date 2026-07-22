from loader import DataLoader
from strategy import MovingAverageCrossStrategy
from backtester import Backtester
from metrics import PerformanceMetrics
from visualizer import Visualizer
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)


def run_backtest(filepath, timeframe):

    print(f"RUNNING BACKTEST ({timeframe})")

    # Load Data
    loader = DataLoader(filepath)
    df = loader.load()

    print(f"\nLoaded {len(df)} candles.")


    # Generate Signals

    strategy = MovingAverageCrossStrategy(
        fast_window=20,
        slow_window=50
    )

    signals = strategy.generate_signals(df)

    # Backtest

    backtester = Backtester(
        signals,
        initial_capital=10000,
        transaction_cost=0.001
    )

    results = backtester.run()

    # Trade Log

    trade_log = backtester.get_trade_log()

    trade_log.to_csv(
        f"outputs/trade_log_{timeframe}.csv",
        index=False
    )

    # Notifications

    backtester.save_notifications()

    notifications = backtester.get_notifications()

    notifications.to_csv(
        f"outputs/notifications_{timeframe}.csv",
        index=False
    )

    # Metrics

    metrics = PerformanceMetrics(
        results,
        trade_log
    )

    summary = metrics.calculate()

    # Charts

    visualizer = Visualizer(
        results,
        timeframe
    )

    visualizer.generate_all(trade_log)

    print("\nPerformance Summary")

    for k, v in summary.items():

        if isinstance(v, float):
            print(f"{k:<30}: {v:.2f}")
        else:
            print(f"{k:<30}: {v}")

    print("\nCharts Saved")

    return summary


def main():

    summary_1h = run_backtest(
        "data/BTCUSDT-klines-1h-2026-01-01_2026-07-16.csv",
        "1h"
    )

    summary_4h = run_backtest(
        "data/BTCUSDT-klines-4h-2026-01-01_2026-07-16.csv",
        "4h"
    )

    comparison = pd.DataFrame(
        {
            "Metric": summary_1h.keys(),
            "1H": summary_1h.values(),
            "4H": summary_4h.values(),
        }
    )

    comparison.to_csv(
        "outputs/comparison.csv",
        index=False
    )

    print("\n")
    print("FINAL COMPARISON")

    print(comparison)

    print("\nComparison saved to outputs/comparison.csv")

if __name__ == "__main__":
    main()