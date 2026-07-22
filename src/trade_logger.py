import pandas as pd


class TradeLogger:

    def __init__(self):

        self.trades = []

    def log_trade(
        self,
        entry_time,
        exit_time,
        entry_price,
        exit_price,
    ):

        trade_return = (
            (exit_price - entry_price)
            / entry_price
        )

        duration = exit_time - entry_time

        pnl = exit_price - entry_price

        self.trades.append(
            {
                "Entry Time": entry_time,
                "Exit Time": exit_time,
                "Holding Period": duration,
                "Entry Price": entry_price,
                "Exit Price": exit_price,
                "PnL": pnl,
                "Return (%)": trade_return * 100,
                "Winning Trade": pnl > 0,
            }
        )

    def to_dataframe(self):

        return pd.DataFrame(self.trades)