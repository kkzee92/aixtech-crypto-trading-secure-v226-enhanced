"""Basic unit tests for validation, anomaly, indicators, and strategy interfaces (v226)."""

from src.security.validator import validate_asset_class, sanitize_symbol
from src.security.anomaly import AnomalyDetector
from src.utils.indicators import regime, rsi_proxy, stoch_rsi_proxy, macd_proxy, bollinger_position_proxy, atr_volatility_proxy
import time

def test_asset_validation():
    assert validate_asset_class("BTC")
    assert validate_asset_class("eth")
    assert not validate_asset_class("INVALID")
    assert not validate_asset_class("")

def test_sanitize():
    assert sanitize_symbol("btc-usd!") == "BTCUSD"
    assert sanitize_symbol(None) == ""
    assert len(sanitize_symbol("a" * 100)) <= 40

def test_anomaly():
    detector = AnomalyDetector()
    assert detector.is_anomalous({"error": "fail"})
    assert detector.is_anomalous({"price": 0, "change_24h": 0})
    assert not detector.is_anomalous({
        "price": 60000, "change_24h": 1.5, "volume_24h": 1e10, "market_cap": 1e12,
        "fetched_at": time.time()
    })
    assert detector.is_anomalous({"price": 1, "change_24h": 50, "volume_24h": 1, "market_cap": 1, "fetched_at": time.time()})
    # Stale data
    assert detector.is_anomalous({
        "price": 100, "change_24h": 1, "volume_24h": 1e9, "market_cap": 1e11,
        "fetched_at": time.time() - 1000
    })

def test_indicators():
    assert regime(15) == "high_volatility"
    assert regime(5) == "trending"
    assert regime(1) == "ranging"
    assert 0 <= rsi_proxy(10) <= 100
    assert 0 <= stoch_rsi_proxy(10) <= 100
    assert -1 <= macd_proxy(5) <= 1
    assert -1.5 <= bollinger_position_proxy(10) <= 1.5
    assert 0 <= atr_volatility_proxy(10) <= 1

if __name__ == "__main__":
    test_asset_validation()
    test_sanitize()
    test_anomaly()
    test_indicators()
    print("All basic tests passed.")
