"""BTC strategy: multi-factor adaptive trend following with volume, MACD/RSI/StochRSI proxies, ATR, regime, and confluence (v226)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import (
    momentum_strength, regime, volume_price_confluence, rsi_proxy,
    stoch_rsi_proxy, macd_proxy, bollinger_position_proxy, atr_volatility_proxy, multi_horizon_confluence
)
from typing import Dict, Any

class BTCStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)

        reg = regime(change)
        mom = momentum_strength(change)
        conf_score = volume_price_confluence(change, volume, mcap)
        rsi = rsi_proxy(change)
        stoch = stoch_rsi_proxy(change)
        macd = macd_proxy(change)
        bb = bollinger_position_proxy(change)
        atr = atr_volatility_proxy(change)
        multi = multi_horizon_confluence(change, conf_score)

        base_conf = 0.48 + mom * 0.20 + abs(conf_score) * 0.12 + abs(macd) * 0.08 + (1 - atr) * 0.05

        if change > 4.0 and conf_score > 0 and macd > 0.2 and reg in ("trending", "high_volatility") and rsi < 78 and stoch < 85 and bb < 1.2 and atr < 0.7:
            action = "LONG_BIAS"
            conf = min(base_conf + 0.22, 0.91)
            reason = f"Strong positive momentum ({change:.1f}%) with volume + MACD confluence in {reg} regime (RSI {rsi:.0f}, Stoch {stoch:.0f}, ATR {atr:.2f})"
        elif change > 2.0 and conf_score >= 0 and multi > 0.3 and atr < 0.85:
            action = "LONG_BIAS"
            conf = min(base_conf + 0.11, 0.76)
            reason = f"Positive 24h momentum with multi-factor support (regime: {reg}, multi {multi:.2f}, ATR {atr:.2f})"
        elif change < -4.0 and conf_score < 0 and macd < -0.2 and rsi > 22 and stoch > 15:
            action = "SHORT_BIAS"
            conf = min(base_conf + 0.17, 0.83)
            reason = f"Strong negative momentum with volume/MACD confirmation in {reg} regime (Stoch {stoch:.0f})"
        elif change < -2.0 and multi < -0.2:
            action = "SHORT_BIAS"
            conf = min(base_conf + 0.07, 0.69)
            reason = f"Negative momentum with confluence (regime: {reg}, ATR {atr:.2f})"
        else:
            action = "NEUTRAL"
            conf = 0.45 + mom * 0.06 + (1 - atr) * 0.04
            reason = f"Range-bound / low conviction in {reg} regime (RSI {rsi:.0f}, BB {bb:.2f}, multi {multi:.2f}, ATR {atr:.2f})"

        return {"action": action, "confidence": conf, "reason": reason}
