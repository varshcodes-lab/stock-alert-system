from logger import logger
from data_sources.nse_source import get_price_from_nse


def get_live_price(symbol):
    data = get_price_from_nse(symbol)

    if data:
        price, volume = data
        return price, volume, "NSE"

    logger.warning(f"No data from NSE for {symbol}")
    return None, None, None
