

import pandas as pd
"""
RSI Indicator Module

Calculates Relative Strength Index (RSI) for intraday signals.
"""


def calculate_rsi(prices, period=14):
    """
    prices: list of closing prices
    period: RSI period (default 14)
    """

    if len(prices) < period + 1:
        return None

    series = pd.Series(prices)

    delta = series.diff()

    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)

    # Calculate average gain over the lookback period
    avg_gain = gain.rolling(window=period).mean()

# Calculate average loss over the lookback period
    avg_loss = loss.rolling(window=period).mean()


    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return round(rsi.iloc[-1], 2)

def calculate_vwap(prices, volumes):
    """
    prices: list of prices
    volumes: list of volumes
    """

    if len(prices) == 0 or len(prices) != len(volumes):
        return None

    total_pv = 0
    total_volume = 0

    for p, v in zip(prices, volumes):
        total_pv += p * v
        total_volume += v

    if total_volume == 0:
        return None

    vwap = total_pv / total_volume
    return round(vwap, 2)

def calculate_volume_spike(volumes, lookback=10):
    """
    volumes: list of recent volumes
    lookback: how many past points to average
    returns: volume ratio (current / average)
    """

    if len(volumes) < lookback + 1:
        return None

    recent = volumes[-1]
    avg_volume = sum(volumes[-(lookback+1):-1]) / lookback

    if avg_volume == 0:
        return None

    ratio = recent / avg_volume
    return round(ratio, 2)

def calculate_ema(prices, period):
    """
    prices: list of prices
    period: EMA period (e.g., 20, 50)
    """
    if len(prices) < period:
        return None

    multiplier = 2 / (period + 1)
    ema = prices[0]

    for price in prices[1:]:
        ema = (price - ema) * multiplier + ema

    return round(ema, 2)
