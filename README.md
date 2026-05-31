# Crypto-Quant

Quantitative crypto research toolkit with five standalone Python modules and a unified **Research Suite** hub. Each module ships with a CLI entry point (`main.py`) and an interactive Streamlit dashboard (`app.py`) built on a shared dark-terminal UI layer.

Built with Python, NumPy, Pandas, Plotly, Streamlit, and scikit-learn for experimentation in market microstructure, liquidity modeling, and financial engineering.

![Crypto-Quant Research Suite Hub](docs/screenshots/hub.png)

---

## Author

**Prince Maurya** — [@alwaysprince05](https://github.com/alwaysprince05)

---

## Research Suite Hub

Launch every dashboard from a single entry point at the repo root:

```bash
streamlit run app.py
```

The hub lists all five research terminals with one-click launch commands. Each module opens its own Streamlit session with live synthetic feeds — no API keys required for the default demo.

| Module | Launch command |
| --- | --- |
| Crypto Market Making Engine | `streamlit run Crypto-Market-Making-Engine/app.py` |
| Funding Rate Arbitrage Dashboard | `streamlit run Funding-Rate-Arbitrage-Dashboard/app.py` |
| Order Flow Imbalance Predictor | `streamlit run Order-Flow-Imbalance-Predictor/app.py` |
| Volatility Surface Modeling System | `streamlit run Volatility-Surface-Modeling-System/app.py` |
| Market Regime Detection Engine | `streamlit run Market-Regime-Detection-Engine/app.py` |

---

## Dashboard previews

### Crypto Market Making Engine

Inventory-aware quoting simulator with spread dynamics, liquidity heatmaps, and execution analytics.

![Crypto Market Making Engine](docs/screenshots/market-making-engine.png)

**Highlights:** quote ladder (mid & spread), order book liquidity heatmap, desk metrics, linear mid-price trend, recent tape.

---

### Funding Rate Arbitrage Dashboard

Cross-exchange perpetual funding monitor with spread scanner and ranked carry opportunities.

![Funding Rate Arbitrage Dashboard](docs/screenshots/funding-rate-arbitrage.png)

**Highlights:** funding rate by exchange, latest funding snapshot, opportunity desk metrics, exchange ranking table.

---

### Order Flow Imbalance Predictor

Microstructure analytics with bid/ask pressure, OFI signals, and short-horizon directional confidence.

![Order Flow Imbalance Predictor](docs/screenshots/order-flow-imbalance.png)

**Highlights:** price with flow-driven drift, bid vs ask volume, flow signal metrics, signal log.

---

### Volatility Surface Modeling System

Implied volatility surface, smile/skew slices, and synthetic options chain analytics.

![Volatility Surface Modeling System](docs/screenshots/volatility-surface.png)

**Highlights:** interactive 3D IV surface, volatility smile tab, options chain tab, chain metrics.

---

### Market Regime Detection Engine

Classify bull, bear, accumulation, and panic states with volatility and momentum overlays.

![Market Regime Detection Engine](docs/screenshots/market-regime-detection.png)

**Highlights:** price colored by detected regime, rolling realized volatility, regime dashboard metrics, distribution and recent states.

---

## Projects

| Project | Description | Stack |
| --- | --- | --- |
| [Crypto-Market-Making-Engine](./Crypto-Market-Making-Engine/) | Bid/ask spread simulator with inventory risk and synthetic order book | Python, NumPy, Pandas, Plotly, Streamlit |
| [Funding-Rate-Arbitrage-Dashboard](./Funding-Rate-Arbitrage-Dashboard/) | Cross-exchange perpetual funding rate scanner and arbitrage analytics | Python, CCXT, Pandas, Plotly, Streamlit |
| [Order-Flow-Imbalance-Predictor](./Order-Flow-Imbalance-Predictor/) | Order book imbalance (OFI) analytics and short-horizon ML forecasts | Python, NumPy, scikit-learn, Plotly, Streamlit |
| [Volatility-Surface-Modeling-System](./Volatility-Surface-Modeling-System/) | Implied volatility surfaces, smiles, skews, and Greeks visualization | Python, NumPy, SciPy, Plotly, Pandas |
| [Market-Regime-Detection-Engine](./Market-Regime-Detection-Engine/) | Bull/bear/accumulation/panic regime classification via clustering | Python, scikit-learn, Pandas, Plotly, yfinance |

---

## Repository structure

```text
Crypto-Quant/
├── LICENSE
├── README.md
├── app.py                          # Research Suite hub (module launcher)
├── ui/                             # Shared Streamlit theme & components
│   ├── theme.py                    # Colors, CSS, Plotly layout defaults
│   ├── components.py               # Headers, metrics, charts, sidebar
│   └── sim_data.py                 # Synthetic feeds for all dashboards
├── docs/
│   └── screenshots/                # Dashboard preview images
├── Crypto-Market-Making-Engine/
├── Funding-Rate-Arbitrage-Dashboard/
├── Order-Flow-Imbalance-Predictor/
├── Volatility-Surface-Modeling-System/
└── Market-Regime-Detection-Engine/
```

Each project directory contains:

```text
<project>/
├── app.py              # Streamlit dashboard
├── main.py             # CLI / batch runner
├── requirements.txt
├── README.md
├── core/               # Quant logic
├── data/               # Data loaders & synthetic feeds
└── visuals/            # Charts and UI helpers
```

---

## Getting started

### Prerequisites

- Python 3.10+
- `pip`

### Install dependencies

Install per module, or install the union of all requirements from any project folder:

```bash
cd Crypto-Market-Making-Engine   # or any project folder
pip install -r requirements.txt
```

Shared dependencies across modules:

```text
streamlit, plotly, numpy, pandas, scikit-learn, scipy, yfinance, ccxt
```

### Run the hub

```bash
git clone https://github.com/alwaysprince05/Crypto-Quant.git
cd Crypto-Quant
pip install -r Crypto-Market-Making-Engine/requirements.txt
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

### Run a single module

```bash
streamlit run Crypto-Market-Making-Engine/app.py
```

### Run the CLI

```bash
cd Crypto-Market-Making-Engine
python main.py
```

---

## UI & design

All dashboards share a unified **Research Terminal** aesthetic:

- Dark radial-gradient background with teal (`#00e5c8`) and violet accents
- Inter typography, glassmorphism cards, and Plotly charts tuned for low-light viewing
- Reusable layout primitives: page headers, status banners, metric rows, sidebar symbol/bar controls
- Deterministic synthetic data seeded per trading pair for reproducible demos

The shared UI layer lives in `ui/` and is imported by both the hub and every module dashboard.

---

## Research focus

- Market microstructure and order flow
- Volatility modeling and options analytics
- Algorithmic trading and liquidity simulation
- Machine learning for regime and direction signals
- Interactive quant visualization

---

## Disclaimer

This repository is for **education and research only**. Nothing here is financial advice, investment guidance, or production-ready trading infrastructure. Use simulated or public data responsibly; live trading carries substantial risk.

---

## License

[MIT License](./LICENSE) — Copyright (c) 2026 Prince Maurya
