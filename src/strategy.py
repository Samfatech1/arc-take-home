import pandas as pd


class MovingAverageCrossStrategy:
    """
    Moving Average Crossover Strategy.

    Parameters

    fast_window : int
        Fast moving average period.

    slow_window : int
        Slow moving average period.
    """

    def __init__(self, fast_window: int, slow_window: int):

        if fast_window >= slow_window:
            raise ValueError(
                "fast_window must be smaller than slow_window."
            )

        self.fast_window = fast_window
        self.slow_window = slow_window

    def generate_signals(self, df):

        data = df.copy()

        # Calculate Moving Averages
        data["fast_ma"] = (
            data["close"]
            .rolling(self.fast_window)
            .mean()
        )

        data["slow_ma"] = (
            data["close"]
            .rolling(self.slow_window)
            .mean()
        )

        # Trend signal
        data["signal"] = 0
        data.loc[
            data["fast_ma"] > data["slow_ma"],
            "signal"
        ] = 1

        # Execute next candle
        data["position"] = (
            data["signal"]
            .shift(1)
            .fillna(0)
            .astype(int)
        )

        # Detect crossovers
        signal_change = data["position"].diff()

        data["buy_signal"] = signal_change == 1
        data["sell_signal"] = signal_change == -1

        return data