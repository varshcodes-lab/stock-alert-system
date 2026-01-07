# strategy.py

def calculate_strategy_score(
    price,
    rsi,
    vwap,
    volume_ratio,
    ema20,
    ema50,
    day_low,
    bullish_candle
):
    """
    Normalized scoring system (MAX SCORE = 10)
    """

    score = 0
    reasons = []

    # ---- RSI (2) ----
    if rsi is not None and 30 <= rsi <= 40:
        score += 2
        reasons.append("RSI oversold (30–40)")

    # ---- VWAP (2) ----
    if vwap is not None and price <= vwap:
        score += 2
        reasons.append("Price below VWAP")

    # ---- Volume Spike (2) ----
    if volume_ratio is not None and volume_ratio >= 1.5:
        score += 2
        reasons.append("Strong volume spike")

    # ---- EMA Trend (1) ----
    if ema20 is not None and ema50 is not None and ema20 > ema50:
        score += 1
        reasons.append("EMA20 > EMA50 (uptrend)")

    # ---- Price Strength (1) ----
    if ema20 is not None and price >= ema20:
        score += 1
        reasons.append("Price above EMA20")

    # ---- Day Low / Support (1) ----
    if day_low is not None and price <= day_low * 1.01:
        score += 1
        reasons.append("Near day low support")

    # ---- Bullish Candle (1) ----
    if bullish_candle:
        score += 1
        reasons.append("Bullish candle confirmation")

    return score, reasons
