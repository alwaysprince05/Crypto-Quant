"""Synthetic datasets for each Crypto-Quant module."""

from __future__ import annotations

import numpy as np
import pandas as pd


def _seed_from_symbol(symbol: str) -> int:
    return sum(ord(c) for c in symbol) % 10_000


def market_making(symbol: str, n: int = 300) -> pd.DataFrame:
    rng = np.random.default_rng(_seed_from_symbol(symbol))
    ts = pd.date_range("2025-01-01", periods=n, freq="min")
    mid = 100 + np.cumsum(rng.normal(0, 0.35, n))
    spread_bps = 4 + np.abs(rng.normal(0, 1.2, n))
    bid = mid - spread_bps / 200
    ask = mid + spread_bps / 200
    inventory = np.cumsum(rng.integers(-3, 4, n))
    return pd.DataFrame(
        {
            "timestamp": ts,
            "mid": mid,
            "bid": bid,
            "ask": ask,
            "spread_bps": spread_bps,
            "inventory": inventory,
            "volume": rng.integers(200, 8000, n),
            "pnl": np.cumsum(rng.normal(12, 45, n)),
        }
    )


def funding_arbitrage(symbol: str, n: int = 168) -> pd.DataFrame:
    rng = np.random.default_rng(_seed_from_symbol(symbol) + 7)
    ts = pd.date_range("2025-01-01", periods=n, freq="h")
    exchanges = ["Binance", "Bybit", "OKX", "Deribit"]
    rows = []
    for t, time in enumerate(ts):
        base = 0.01 + 0.005 * np.sin(t / 12)
        for ex in exchanges:
            rows.append(
                {
                    "timestamp": time,
                    "exchange": ex,
                    "funding_rate_pct": (base + rng.normal(0, 0.003)) * 100,
                    "open_interest": rng.integers(50_000, 500_000),
                }
            )
    df = pd.DataFrame(rows)
    pivot = df.pivot_table(index="timestamp", columns="exchange", values="funding_rate_pct")
    df["arb_spread_bps"] = (pivot.max(axis=1) - pivot.min(axis=1)).reindex(df["timestamp"]).values * 100
    return df


def order_flow(symbol: str, n: int = 300) -> pd.DataFrame:
    rng = np.random.default_rng(_seed_from_symbol(symbol) + 13)
    ts = pd.date_range("2025-01-01", periods=n, freq="min")
    bid_vol = rng.integers(100, 5000, n)
    ask_vol = rng.integers(100, 5000, n)
    ofi = (bid_vol - ask_vol) / (bid_vol + ask_vol + 1e-9)
    price = 100 + np.cumsum(ofi * 0.08 + rng.normal(0, 0.15, n))
    signal = np.where(ofi > 0.15, "Bullish", np.where(ofi < -0.15, "Bearish", "Neutral"))
    confidence = np.clip(50 + 40 * np.abs(ofi) + rng.normal(0, 5, n), 35, 98)
    return pd.DataFrame(
        {
            "timestamp": ts,
            "price": price,
            "bid_volume": bid_vol,
            "ask_volume": ask_vol,
            "ofi": ofi,
            "signal": signal,
            "confidence": confidence,
        }
    )


def volatility_surface(symbol: str) -> tuple[np.ndarray, np.ndarray, np.ndarray, pd.DataFrame]:
    rng = np.random.default_rng(_seed_from_symbol(symbol) + 21)
    strikes = np.linspace(0.85, 1.15, 25)
    tenors = np.array([7, 14, 30, 60, 90, 180])
    spot = 100.0
    z = np.zeros((len(tenors), len(strikes)))
    for i, t in enumerate(tenors):
        skew = 0.08 * (strikes - 1.0)
        smile = 0.12 * (strikes - 1.0) ** 2
        z[i] = 0.45 + smile + skew + rng.normal(0, 0.02, len(strikes))
    chain = []
    for t in tenors:
        for k in strikes:
            iv = 0.45 + 0.12 * (k - 1.0) ** 2 + 0.08 * (k - 1.0) + rng.normal(0, 0.01)
            chain.append(
                {
                    "tenor_days": t,
                    "strike_pct": round(k * 100, 1),
                    "iv_pct": round(iv * 100, 2),
                    "delta": round(max(-1, min(1, (k - 1) * 2)), 3),
                }
            )
    return strikes, tenors, z, pd.DataFrame(chain)


def market_regime(symbol: str, n: int = 300) -> pd.DataFrame:
    rng = np.random.default_rng(_seed_from_symbol(symbol) + 31)
    ts = pd.date_range("2025-01-01", periods=n, freq="min")
    regimes = np.array(["Bull", "Bear", "Accumulation", "Panic"])
    labels = rng.choice(regimes, n, p=[0.35, 0.2, 0.3, 0.15])
    drift = {"Bull": 0.12, "Bear": -0.14, "Accumulation": 0.02, "Panic": -0.35}
    vol_mult = {"Bull": 0.8, "Bear": 1.1, "Accumulation": 0.5, "Panic": 2.2}
    rets = np.array([rng.normal(drift[r], 0.2 * vol_mult[r]) for r in labels])
    price = 100 + np.cumsum(rets)
    realized_vol = pd.Series(rets).rolling(20, min_periods=5).std().bfill().values
    momentum = pd.Series(price).pct_change(10).fillna(0).values
    return pd.DataFrame(
        {
            "timestamp": ts,
            "price": price,
            "regime": labels,
            "returns": rets,
            "realized_vol": realized_vol,
            "momentum": momentum,
        }
    )


def liquidity_matrix(rng: np.random.Generator, size: int = 24) -> np.ndarray:
    base = rng.normal(0, 1, (size, size))
    return np.clip(base + rng.random((size, size)) * 0.5, -2.5, 2.5)
