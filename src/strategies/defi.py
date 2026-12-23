"""DeFi strategy: liquidity/volume confluence with momentum, risk flags, ATR, and adaptive factors (v226)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import volume_price_confluence, regime, rsi_proxy, macd_proxy, atr_volatility_proxy
from typing import Dict, Any

class DeFiStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)
        reg = regime(change)
        conf_score = volume_price_confluence(change, volume, mcap)
        rsi = rsi_proxy(change)
        macd = macd_proxy(change)
        atr = atr_volatility_proxy(change)

        if change > 5.5 and conf_score > 0.08 and macd > 0.15 and reg != "high_volatility" and atr < 0.65:
            action = "LONG_BIAS"
            conf = 0.71
            reason = f"Positive liquidity/volume confluence supporting upside in {reg} regime (MACD {macd:.2f}, ATR {atr:.2f})"
        elif change < -5.5 and conf_score < -0.04 and macd < -0.1:
            action = "SHORT_BIAS"
            conf = 0.68
            reason = f"Negative momentum with volume confirmation — elevated protocol risk flag (ATR {atr:.2f})"
        else:
            action = "NEUTRAL"
            conf = 0.53
            reason = f"DeFi monitoring: moderate activity in {reg} regime (RSI {rsi:.0f}, conf {conf_score:.2f}, ATR {atr:.2f})"
        return {"action": action, "confidence": conf, "reason": reason}
