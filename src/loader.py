import pandas as pd


class DataLoader:
    """
    Loads and preprocesses Binance candlestick data.
    """

    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):
        df = pd.read_csv(self.file_path)

        # Convert timestamps
        df["open_time"] = pd.to_datetime(df["open_time"])
        df["close_time"] = pd.to_datetime(df["close_time"])

        # Ensure chronological order
        df = df.sort_values("open_time").reset_index(drop=True)

        return df