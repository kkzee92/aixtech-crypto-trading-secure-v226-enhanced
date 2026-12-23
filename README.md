# Automated Cryptocurrency Trading Information System v226 Enhanced

**Paper-only / Educational / Research-oriented system. No live trading.**

Enhanced automated cryptocurrency trading *information* system featuring:
- Strengthened zero-trust cyber and data security architecture with multi-factor anomaly detection (price consistency, freshness, volume, extreme moves), audit-friendly design, and expanded threat modeling
- Multi-factor adaptive trading strategies tailored per asset class with refined indicator proxies (RSI, Stochastic RSI, MACD-style, Bollinger position, ATR volatility, volume-price confluence, multi-horizon regime)
- Adaptive weighting, confluence scoring, and regime-dependent filters across factors
- Advanced input validation, sanitization, and resilience in data layer

**No real order placement, no withdrawals, no API keys required for basic operation.** All outputs are informational signals only.

Builds upon v225, prior versions, and research frameworks referencing zeekiankok92 patterns.

## Key Enhancements in v226

- New proxy indicators: Stochastic RSI approximation, ATR-style volatility proxy, enhanced multi-horizon confluence with short/long components
- Adaptive confidence scoring incorporating volatility regime and more factors with dynamic weights
- Tightened and expanded anomaly thresholds including price-change consistency and multi-factor integrity checks
- Improved data fetcher with v226 User-Agent, better error classification, and resilience
- Expanded security documentation covering adaptive thresholds, multi-source consensus ideas, logging integrity, and supply-chain hygiene
- Refined per-asset-class thresholds, adaptive filters, and clearer informational reason strings
- Updated tests covering new indicator and anomaly paths

## Asset Class Strategies

- **BTC**: Multi-horizon trend following with volume confirmation, MACD/RSI/StochRSI proxies, ATR volatility filter, regime adaptation, and confluence scoring
- **ETH**: Momentum plus relative strength approximation vs majors, with overbought/oversold, Bollinger, and volatility filters
- **Altcoins**: Mean-reversion with volatility regime filters, correlation awareness proxies, liquidity checks, extreme-move detection, and adaptive bands
- **Stablecoins**: Enhanced depeg detection, peg stability monitoring, anomalous volume flags, and consistency checks
- **DeFi tokens**: Liquidity/volume confluence with protocol risk flags, momentum filters, volatility awareness, and adaptive thresholds

## Security Architecture

See `src/security/README.md` for details. Core principles:
- Zero-trust for all external data
- Least privilege modular components
- No hardcoded secrets
- Multi-factor anomaly flagging (price, volume, freshness, integrity, consistency) before signal generation
- Audit-friendly structured outputs
- Input sanitization to prevent injection

## Structure

```
/
├── src/
│   ├── security/
│   │   ├── validator.py
│   │   ├── anomaly.py
│   │   └── README.md
│   ├── strategies/
│   │   ├── base.py
│   │   ├── btc.py
│   │   ├── eth.py
│   │   ├── alt.py
│   │   ├── stable.py
│   │   └── defi.py
│   ├── data/
│   │   └── fetcher.py
│   ├── utils/
│   │   └── indicators.py
│   └── main.py
├── config/
│   └── settings.example.yaml
├── tests/
│   └── test_basic.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Setup & Usage

```bash
pip install -r requirements.txt
python -m src.main --asset BTC
python -m src.main --asset ETH --symbol ethereum --verbose
python -m src.main --asset ALT --json
```

## Disclaimer

This is for educational and research purposes only. Cryptocurrency trading involves substantial risk of loss. This system does not provide financial advice or trading recommendations. Past performance is not indicative of future results. Always conduct your own research (DYOR) and consult professionals. The authors are not liable for any losses.

Inspired by secure software engineering practices and AI-agent harness patterns.
