#!/usr/bin/env python3
"""
Main entry point for the Automated Crypto Trading Information System v226 Enhanced.
Paper-only informational signals with multi-factor security gates and refined strategies.
"""

import argparse
import json
from src.data.fetcher import DataFetcher
from src.strategies.btc import BTCStrategy
from src.strategies.eth import ETHStrategy
from src.strategies.alt import AltStrategy
from src.strategies.stable import StableStrategy
from src.strategies.defi import DeFiStrategy
from src.security.anomaly import AnomalyDetector
from src.security.validator import validate_asset_class, sanitize_symbol

def get_strategy(asset_class: str):
    strategies = {
        "BTC": BTCStrategy,
        "ETH": ETHStrategy,
        "ALT": AltStrategy,
        "STABLE": StableStrategy,
        "DEFI": DeFiStrategy,
    }
    cls = strategies.get(asset_class.upper())
    if not cls:
        raise ValueError(f"Unknown asset class: {asset_class}")
    return cls()

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v226 Enhanced")
    parser.add_argument("--asset", default="BTC", help="Asset class: BTC, ETH, ALT, STABLE, DEFI")
    parser.add_argument("--symbol", default=None, help="Specific symbol (optional, sanitized)")
    parser.add_argument("--verbose", action="store_true", help="Verbose output including raw data summary")
    parser.add_argument("--json", action="store_true", help="Output signal as JSON")
    args = parser.parse_args()

    asset = args.asset.upper()
    if not validate_asset_class(asset):
        print(f"Invalid asset class: {asset}. Supported: BTC, ETH, ALT, STABLE, DEFI")
        return

    symbol = sanitize_symbol(args.symbol) if args.symbol else None

    fetcher = DataFetcher()
    detector = AnomalyDetector()
    strategy = get_strategy(asset)

    data = fetcher.fetch(asset, symbol)
    if detector.is_anomalous(data):
        msg = "ANOMALY DETECTED: Data feed may be unreliable, extreme, stale, or inconsistent. Signal suppressed for safety."
        if args.json:
            print(json.dumps({"status": "anomaly", "message": msg, "asset": asset, "version": "v226"}))
        else:
            print(msg)
            if args.verbose:
                print(f"Raw data summary: {{k: data.get(k) for k in list(data)[:6]}}")
        return

    signal = strategy.generate_signal(data)
    result = {
        "version": "v226-enhanced",
        "asset_class": asset,
        "symbol": symbol or data.get("id"),
        "action": signal["action"],
        "confidence": round(signal["confidence"], 2),
        "reason": signal["reason"],
        "note": "Informational only. No trading advice. DYOR."
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Asset Class: {asset}")
        if symbol:
            print(f"Symbol: {symbol}")
        print(f"Signal: {signal['action']} (confidence: {signal['confidence']:.2f})")
        print(f"Reason: {signal['reason']}")
        if args.verbose:
            print(f"Price: {data.get('price')} | 24h Change: {data.get('change_24h'):.2f}% | Volume: {data.get('volume_24h')}")
        print("---")
        print("Note: Informational only. No trading advice. DYOR.")

if __name__ == "__main__":
    main()
