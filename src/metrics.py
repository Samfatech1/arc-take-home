import numpy as np
import pandas as pd


class PerformanceMetrics:
    """
    Computes performance metrics for a trading strategy.
    """

    def __init__(self, results: pd.DataFrame, trade_log: pd.DataFrame):
        self.results = results
        self.trade_log = trade_log

    def calculate(self):

        df = self.results

        strategy_returns = df["strategy_return"]

        market_returns = df["market_return"]

        strategy_equity = df["strategy_equity"]

        buy_hold_equity = df["buy_hold_equity"]

        # Portfolio Returns
   

        strategy_total_return = (
            strategy_equity.iloc[-1] / strategy_equity.iloc[0] - 1
        ) * 100

        buy_hold_total_return = (
            buy_hold_equity.iloc[-1] / buy_hold_equity.iloc[0] - 1
        ) * 100


        # Volatility
        periods_per_year = 24 * 365
        volatility = (
            strategy_returns.std()
            * np.sqrt(periods_per_year)
        )

        # Sharpe Ratio

        if strategy_returns.std() == 0:
            sharpe = 0
        else:
            sharpe = (
                strategy_returns.mean()
                / strategy_returns.std()
            ) * np.sqrt(len(strategy_returns))

        # Drawdown

        running_max = strategy_equity.cummax()

        drawdown = (
            strategy_equity - running_max
        ) / running_max

        max_drawdown = drawdown.min() * 100

        # Trade Statistics

        total_trades = len(self.trade_log)

        winning_trades = self.trade_log[
            self.trade_log["Winning Trade"] == True
        ]

        losing_trades = self.trade_log[
            self.trade_log["Winning Trade"] == False
        ]

        win_rate = (
            len(winning_trades) / total_trades * 100
            if total_trades > 0
            else 0
        )

        avg_trade = (
            self.trade_log["Return (%)"].mean()
            if total_trades > 0
            else 0
        )

        best_trade = (
            self.trade_log["Return (%)"].max()
            if total_trades > 0
            else 0
        )

        worst_trade = (
            self.trade_log["Return (%)"].min()
            if total_trades > 0
            else 0
        )

        # Profit Factor

        gross_profit = winning_trades["Return (%)"].sum()

        gross_loss = abs(losing_trades["Return (%)"].sum())

        profit_factor = (
            gross_profit / gross_loss
            if gross_loss > 0
            else float("inf")
        )

        # Average Holding Time

        avg_holding = (
            self.trade_log["Holding Period"].mean()
            if total_trades > 0
            else pd.Timedelta(0)
        )


        # Largest Winner / Loser

        largest_winner = (
            winning_trades["PnL"].max()
            if len(winning_trades) > 0
            else 0
        )

        largest_loser = (
            losing_trades["PnL"].min()
            if len(losing_trades) > 0
            else 0
        )

        return {
            "Strategy Return (%)": strategy_total_return,
            "Buy & Hold Return (%)": buy_hold_total_return,
            "Volatility": volatility,
            "Sharpe Ratio": sharpe,
            "Maximum Drawdown (%)": max_drawdown,
            "Total Trades": total_trades,
            "Win Rate (%)": win_rate,
            "Average Trade (%)": avg_trade,
            "Best Trade (%)": best_trade,
            "Worst Trade (%)": worst_trade,
            "Profit Factor": profit_factor,
            "Average Holding Time": avg_holding,
            "Largest Winner": largest_winner,
            "Largest Loser": largest_loser,
        }