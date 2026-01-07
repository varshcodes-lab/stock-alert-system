

def calculate_risk_levels(
    entry_price,
    capital=10000,
    risk_percent=1,
    reward_risk=1.5
):
    """
    Calculates Stop Loss, Target, and Position Size
    """

    risk_amount = capital * (risk_percent / 100)

    stop_loss = entry_price * (1 - risk_percent / 100)
    risk_per_share = entry_price - stop_loss

    if risk_per_share <= 0:
        return None

    quantity = int(risk_amount / risk_per_share)

    target = entry_price + (risk_per_share * reward_risk)

    return {
        "entry": round(entry_price, 2),
        "stop_loss": round(stop_loss, 2),
        "target": round(target, 2),
        "quantity": quantity,
        "risk_amount": round(risk_amount, 2)
    }
