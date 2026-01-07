

import time
from config import SYMBOLS, FETCH_INTERVAL
from logger import logger
from data_sources.price_router import get_live_price
from indicators import (
    calculate_rsi,
    calculate_vwap,
    calculate_volume_spike,
    calculate_ema
)
from strategy import calculate_strategy_score
from risk_management import calculate_risk_levels
from paper_trading import PaperTradeManager


# In-memory storage

price_history = {}
volume_history = {}
day_low_tracker = {}
previous_price = {}

paper_trader = PaperTradeManager()


def is_bullish_candle(prev_price, current_price):
    return prev_price is not None and current_price > prev_price


def main():
    logger.info("Stock Alert App started")

    try:
        while True:
            for stock in SYMBOLS:
                price, volume, source = get_live_price(stock)

                if not price:
                    print(f"{stock} | Price unavailable")
                    continue

                #  PRICE HISTORY 
                price_history.setdefault(stock, []).append(price)
                price_history[stock] = price_history[stock][-50:]

                #  DAY LOW 
                day_low_tracker[stock] = min(
                    day_low_tracker.get(stock, price),
                    price
                )

                #  VOLUME 
                if volume:
                    volume_history.setdefault(stock, []).append(volume)
                else:
                    volume_history.setdefault(stock, []).append(0)

                volume_history[stock] = volume_history[stock][-50:]

                #  INDICATORS 
                rsi = calculate_rsi(price_history[stock])
                vwap = calculate_vwap(price_history[stock], volume_history[stock])
                volume_ratio = calculate_volume_spike(volume_history[stock])
                ema20 = calculate_ema(price_history[stock], 20)
                ema50 = calculate_ema(price_history[stock], 50)

                # - CANDLE 
                bullish_candle = is_bullish_candle(
                    previous_price.get(stock),
                    price
                )
                previous_price[stock] = price

                #  STRATEGY SCORE 
                score, reasons = calculate_strategy_score(
                    price=price,
                    rsi=rsi,
                    vwap=vwap,
                    volume_ratio=volume_ratio,
                    ema20=ema20,
                    ema50=ema50,
                    day_low=day_low_tracker.get(stock),
                    bullish_candle=bullish_candle
                )

                #  STRONG BUY 
                if score >= 8:
                    risk = calculate_risk_levels(entry_price=price)

                    if risk:
                        paper_trader.open_trade(
                            stock=stock,
                            entry=risk["entry"],
                            target=risk["target"],
                            stop_loss=risk["stop_loss"],
                            quantity=risk["quantity"]
                        )

                        print(
                            f"\n🔥 STRONG BUY ALERT 🔥 | {stock}\n"
                            f"Entry: ₹{risk['entry']}\n"
                            f"Target: ₹{risk['target']}\n"
                            f"Stop Loss: ₹{risk['stop_loss']}\n"
                            f"Quantity: {risk['quantity']}\n"
                            f"Risk: ₹{risk['risk_amount']}\n"
                            f"Score: {score}/10\n"
                            f"Reasons: {', '.join(reasons)}\n"
                        )

                elif score >= 6:
                    print(
                        f"⚠️ GOOD SETUP | {stock} | "
                        f"Score: {score}/10 | "
                        f"RSI: {rsi if rsi else '...'} | "
                        f"VWAP: {vwap if vwap else '...'}"
                    )

                else:
                    print(
                        f"{stock} | ₹{price} | "
                        f"RSI: {rsi if rsi else '...'} | "
                        f"VWAP: {vwap if vwap else '...'}"
                    )

               
                paper_trader.update_price(stock, price)

            time.sleep(FETCH_INTERVAL)

    except KeyboardInterrupt:
        print("\n🛑 App stopped by user")
        logger.info("Stock Alert App stopped manually")


if __name__ == "__main__":
    main()
