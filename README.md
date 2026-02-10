
# Limit Order Book Simulator & Execution Algos (VWAP/TWAP/POV)

**Goal:** Backtest-ready LOB with microstructure-respecting fills and baseline execution algos.

**Features**
- Price-time priority matching engine.
- Good-till-cancel (GTC) & Immediate-or-Cancel (IOC) orders.
- VWAP, TWAP, POV execution strategies with slippage tracking.
- Deterministic tests and benchmark script.

## Quick Start
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python src/backtest.py
```
