# paper_trading.py

import csv
import os
from datetime import datetime

TRADES_FILE = "trades.csv"


class PaperTradeManager:
    def __init__(self):
        self.open_trades = {}
        self._init_csv()

    def _init_csv(self):
        if not os.path.exists(TRADES_FILE):
            with open(TRADES_FILE, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "Time",
                    "Stock",
                    "Entry",
                    "Target",
                    "StopLoss",
                    "Quantity",
                    "Result",
                    "PnL"
                ])

    def open_trade(self, stock, entry, target, stop_loss, quantity):
        if stock in self.open_trades:
            return  # already open

        self.open_trades[stock] = {
            "entry": entry,
            "target": target,
            "stop_loss": stop_loss,
            "quantity": quantity
        }

    def update_price(self, stock, price):
        if stock not in self.open_trades:
            return

        trade = self.open_trades[stock]

        if price >= trade["target"]:
            self._close_trade(stock, "WIN", trade["target"])
        elif price <= trade["stop_loss"]:
            self._close_trade(stock, "LOSS", trade["stop_loss"])

    def _close_trade(self, stock, result, exit_price):
        trade = self.open_trades.pop(stock)

        pnl = (exit_price - trade["entry"]) * trade["quantity"]

        with open(TRADES_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                stock,
                trade["entry"],
                trade["target"],
                trade["stop_loss"],
                trade["quantity"],
                result,
                round(pnl, 2)
            ])
