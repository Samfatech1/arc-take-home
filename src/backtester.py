import pandas as pd
from trade_logger import TradeLogger
from notifier import StrategyNotifier


class Backtester:

    def __init__(
        self,
        data,
        initial_capital=10000,
        transaction_cost=0.001,
    ):

        self.data = data.copy()
        self.initial_capital = initial_capital
        self.transaction_cost = transaction_cost

        self.trade_logger = TradeLogger()
        self.notifier = StrategyNotifier()

    def run(self):

        df = self.data.copy()

        # Execute trades on the NEXT candle
        df["executed_position"] = (
            df["position"]
            .shift(1)
            .fillna(0)
        )

        df = self._calculate_returns(df)

        df = self._simulate_trades(df)

        df = self._build_equity_curve(df)

        # Backtest Summary Notification
        self.notifier.notify(
            level="SUMMARY",
            event="BACKTEST COMPLETE",
            message="Strategy execution finished successfully.",
        )

        return df

    def _calculate_returns(self, df):

        df["market_return"] = (
            df["close"]
            .pct_change()
            .fillna(0)
        )

        df["strategy_return"] = (
            df["market_return"]
            * df["executed_position"]
        )

        return df

    def _simulate_trades(self, df):

        in_trade = False

        entry_price = None
        entry_time = None

        # Execute trades using the NEXT candle
        for i in range(len(df) - 1):

            row = df.iloc[i]
            next_row = df.iloc[i + 1]

            # BUY
            if row["buy_signal"] and not in_trade:

                in_trade = True

                entry_price = next_row["open"]
                entry_time = next_row["open_time"]

                self.notifier.notify(
                    level="INFO",
                    event="BUY",
                    timestamp=entry_time,
                    message=(
                        f"Entered LONG position at "
                        f"${entry_price:,.2f}"
                    ),
                )

            # SELL
            elif row["sell_signal"] and in_trade:

                exit_price = next_row["open"]
                exit_time = next_row["open_time"]

                self.trade_logger.log_trade(
                    entry_time,
                    exit_time,
                    entry_price,
                    exit_price,
                )

                self.notifier.notify(
                    level="INFO",
                    event="SELL",
                    timestamp=exit_time,
                    message=(
                        f"Exited LONG position at "
                        f"${exit_price:,.2f}"
                    ),
                )

                in_trade = False

        return df

    def _build_equity_curve(self, df):

        trades = (
            df["executed_position"]
            .diff()
            .abs()
            .fillna(0)
        )

        # Apply transaction costs
        df["strategy_return"] -= (
            trades * self.transaction_cost
        )

        # Strategy Equity
        df["strategy_equity"] = (
            self.initial_capital
            * (1 + df["strategy_return"]).cumprod()
        )

        # Buy & Hold Equity
        df["buy_hold_equity"] = (
            self.initial_capital
            * (1 + df["market_return"]).cumprod()
        )

        # Running Maximum Equity
        running_max = df["strategy_equity"].cummax()

        # Drawdown
        df["drawdown"] = (
            df["strategy_equity"]
            - running_max
        ) / running_max

        # Maximum Drawdown Alert
        max_drawdown = df["drawdown"].min()

        if max_drawdown <= -0.10:

            self.notifier.notify(
                level="WARNING",
                event="DRAWDOWN",
                message=(
                    f"Drawdown exceeded 10% "
                    f"({max_drawdown:.2%})"
                ),
            )

        return df

    def get_trade_log(self):

        return self.trade_logger.to_dataframe()

    def get_notifications(self):

        return pd.DataFrame(
            self.notifier.get_events()
        )

    def save_notifications(
        self,
        filename="outputs/notifications.csv",
    ):

        self.get_notifications().to_csv(
            filename,
            index=False,
        )