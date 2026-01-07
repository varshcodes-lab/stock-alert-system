

import requests
from logger import logger

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Referer": "https://www.nseindia.com"
}

def get_price_from_nse(symbol):
    try:
        url = f"https://www.nseindia.com/api/quote-equity?symbol={symbol}"
        response = requests.get(url, headers=HEADERS, timeout=5)

        if response.status_code != 200:
            return None

        data = response.json()

        price = data.get("priceInfo", {}).get("lastPrice")

        volume = (
            data.get("priceInfo", {})
                .get("totalTradedVolume")
        )

        return price, volume

    except Exception as e:
        logger.error(f"NSE fetch failed for {symbol}: {e}")
        return None
