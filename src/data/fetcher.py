"""Data fetcher with enhanced security-aware retries, timeouts, and error handling for v226."""

import requests
import time
from typing import Dict, Any, Optional

class DataFetcher:
    def __init__(self, timeout: int = 10, max_retries: int = 3):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "CryptoInfoSystem/v226-Enhanced (research only; zero-trust)",
            "Accept": "application/json"
        })
        self.timeout = timeout
        self.max_retries = max_retries

    def fetch(self, asset_class: str, symbol: Optional[str] = None) -> Dict[str, Any]:
        """Fetch price data with retries and basic circuit-breaker behavior."""
        asset_class = asset_class.upper()
        id_map = {
            "BTC": "bitcoin",
            "ETH": "ethereum",
            "ALT": "solana",
            "STABLE": "tether",
            "DEFI": "uniswap",
        }
        coin_id = symbol.lower() if symbol else id_map.get(asset_class, "bitcoin")

        url = (
            f"https://api.coingecko.com/api/v3/simple/price"
            f"?ids={coin_id}&vs_currencies=usd"
            f"&include_24hr_change=true&include_24hr_vol=true&include_market_cap=true"
        )

        for attempt in range(self.max_retries):
            try:
                resp = self.session.get(url, timeout=self.timeout)
                resp.raise_for_status()
                data = resp.json()
                if coin_id not in data:
                    return {"error": "Coin not found", "price": 0, "change_24h": 0, "volume_24h": 0, "market_cap": 0, "fetched_at": time.time()}
                coin_data = data[coin_id]
                return {
                    "id": coin_id,
                    "price": coin_data.get("usd", 0),
                    "change_24h": coin_data.get("usd_24h_change", 0),
                    "volume_24h": coin_data.get("usd_24h_vol", 0),
                    "market_cap": coin_data.get("usd_market_cap", 0),
                    "raw": coin_data,
                    "fetched_at": time.time()
                }
            except Exception as e:
                if attempt == self.max_retries - 1:
                    return {"error": str(e), "price": 0, "change_24h": 0, "volume_24h": 0, "market_cap": 0, "fetched_at": time.time()}
                time.sleep(1.5 ** attempt)
        return {"error": "Max retries exceeded", "price": 0, "fetched_at": time.time()}
