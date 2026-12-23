"""Enhanced multi-factor anomaly detection for data feeds under zero-trust model (v226)."""

import time
from typing import Dict, Any

class AnomalyDetector:
    def __init__(self, extreme_threshold: float = 38.0, volume_anomaly_factor: float = 75.0, max_age_seconds: float = 280.0):
        self.extreme_threshold = extreme_threshold
        self.volume_anomaly_factor = volume_anomaly_factor
        self.max_age_seconds = max_age_seconds

    def is_anomalous(self, data: Dict[str, Any]) -> bool:
        if not data or "error" in data:
            return True
        price = data.get("price", 0)
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)
        fetched_at = data.get("fetched_at", 0)

        if price <= 0 or not isinstance(price, (int, float)) or price > 1e8:
            return True
        if abs(change) > self.extreme_threshold:
            return True
        # Price-change consistency rough check (extreme moves with tiny price unlikely)
        if abs(change) > 20 and price < 0.01:
            return True
        if volume <= 0 and mcap > 1e6:
            return True
        if volume > 0 and mcap > 0 and (volume / mcap) > self.volume_anomaly_factor:
            return True
        if mcap < 0:
            return True
        # Data freshness check (zero-trust on staleness)
        if fetched_at > 0 and (time.time() - fetched_at) > self.max_age_seconds:
            return True
        return False
