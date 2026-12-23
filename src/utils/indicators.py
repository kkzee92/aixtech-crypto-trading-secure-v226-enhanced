"""Proxy indicator utilities for multi-factor strategies (v226 enhanced)."""

from typing import Dict, Any

def momentum_strength(change_24h: float) -> float:
    """Normalized momentum strength proxy [0, 1]."""
    return min(abs(change_24h) / 15.0, 1.0)

def regime(change_24h: float) -> str:
    """Simple regime classification based on 24h move."""
    abs_c = abs(change_24h)
    if abs_c > 12.0:
        return "high_volatility"
    elif abs_c > 3.5:
        return "trending"
    else:
        return "ranging"

def volume_price_confluence(change_24h: float, volume_24h: float, market_cap: float) -> float:
    """Rough confluence score: positive when volume supports price direction."""
    if market_cap <= 0 or volume_24h <= 0:
        return 0.0
    vol_ratio = volume_24h / market_cap
    direction = 1 if change_24h > 0 else -1
    return direction * min(vol_ratio * 5.0, 0.4)

def rsi_proxy(change_24h: float) -> float:
    """Crude RSI-like proxy from single-period change (0-100 scale)."""
    normalized = max(min(change_24h / 20.0, 1.0), -1.0)
    return 50 + normalized * 40

def stoch_rsi_proxy(change_24h: float) -> float:
    """Stochastic RSI approximation (0-100)."""
    rsi = rsi_proxy(change_24h)
    # Simple mapping emphasizing extremes
    return max(0.0, min(100.0, (rsi - 20) * 1.25))

def macd_proxy(change_24h: float) -> float:
    """MACD-style proxy: short vs longer momentum approximation (positive = bullish)."""
    return max(min(change_24h / 10.0, 1.0), -1.0)

def bollinger_position_proxy(change_24h: float) -> float:
    """Bollinger-like position: >1 overbought zone, <-1 oversold zone, 0 mid."""
    return max(min(change_24h / 8.0, 1.5), -1.5)

def atr_volatility_proxy(change_24h: float) -> float:
    """ATR-style volatility proxy normalized [0, 1]."""
    return min(abs(change_24h) / 20.0, 1.0)

def multi_horizon_confluence(change_24h: float, volume_score: float) -> float:
    """Combined multi-factor confluence score [-1, 1]."""
    mom = momentum_strength(change_24h)
    direction = 1 if change_24h > 0 else -1
    vol_weight = 0.45 if abs(volume_score) > 0.1 else 0.3
    return direction * (mom * (1 - vol_weight) + abs(volume_score) * vol_weight)
