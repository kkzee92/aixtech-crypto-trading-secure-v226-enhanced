"""Input validation and sanitization for zero-trust inputs (v226 enhanced)."""

import re
from typing import Optional

ALLOWED_ASSET_CLASSES = {"BTC", "ETH", "ALT", "STABLE", "DEFI"}

def sanitize_symbol(symbol: Optional[str]) -> str:
    if not symbol:
        return ""
    cleaned = re.sub(r"[^A-Za-z0-9]", "", symbol).upper()[:40]
    return cleaned

def validate_asset_class(asset: str) -> bool:
    return bool(asset) and asset.upper() in ALLOWED_ASSET_CLASSES

def validate_price(price: float) -> bool:
    return isinstance(price, (int, float)) and 0 < price < 1e9
