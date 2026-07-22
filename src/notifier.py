from datetime import datetime
import pandas as pd

class StrategyNotifier:

    def __init__(self):

        self.events = []

    def notify(
        self,
        level,
        event,
        message,
        timestamp=None,
    ):

        if timestamp is None:
            timestamp = datetime.now()

        event_data = {
            "time": timestamp,
            "level": level,
            "event": event,
            "message": message,
        }

        self.events.append(event_data)

        print(
            f"[{level}] "
            f"{timestamp} | "
            f"{event} | "
            f"{message}"
        )

    def get_events(self):
        return pd.DataFrame(self.events)