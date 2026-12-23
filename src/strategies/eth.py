"""ETH strategy: momentum + relative strength with RSI, StochRSI, Bollinger, ATR, and regime filters (v226)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import regime, rsi_proxy, stoch_rsi_proxy, momentum_strength, bollinger_position_proxy, macd_proxy, atr_volatility_proxy
from typing import Dict, Any

class ETHStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        reg = regime(change)
        rsi = rsi_proxy(change)
        stoch = stoch_rsi_proxy(change)
        mom = momentum_strength(change)
        bb = bollinger_position_proxy(change)
        macd = macd_proxy(change)
        atr = atr_volatility_proxy(change)

        if change > 3.0 and rsi < 72 and stoch < 80 and bb < 1.0 and macd > 0.1 and reg != "high_volatility" and atr < 0.6:
            action = "LONG_BIAS"
            conf = 0.65 + mom * 0.15
            reason = f"Positive momentum with relative strength (regime {reg}, RSI {rsi:.0f}, Stoch {stoch:.0f}, BB {bb:.2f}, ATR {atr:.2f})"
        elif change < -3.5 and rsi > 28 and stoch > 20 and macd < -0.1:
            action = "SHORT_BIAS"
            conf = 0.63 + mom * 0.12
            reason = f"Underperforming / negative relative strength in {reg} regime (ATR {atr:.2f})"
        else:
            action = "NEUTRAL"
            conf = 0.51 + abs(macd) * 0.05 + (1 - atr) * 0.03
            reason = f"ETH relative strength monitoring - neutral in {reg} regime (BB {bb:.2f}, ATR {atr:.2f})"
        return {"action": action, "confidence": conf, "reason": reason}
