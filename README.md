# OKX Research Automation Prototype

A FastAPI application for synthetic and live-candle strategy backtesting, with a browser dashboard and SQLite run history.

## Run locally

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m app
```

The API listens on `http://127.0.0.1:8000`. Open `/dashboard` for the UI or `/docs` for the interactive API documentation.

## Run with Docker

```bash
docker compose up --build
```

## Main endpoints

- `GET /health` — health check
- `GET /strategies` — available strategies
- `GET /research` — run a synthetic backtest
- `GET /backtest` — backtest recent OKX candles
- `GET /compare` — compare strategies against synthetic data
- `GET /runs` — list persisted backtest runs
- `GET /dashboard` — browser dashboard
- `GET /export?format=json|csv` — export synthetic backtest results

The available strategies are `ema_rsi`, `sma_cross`, and `momentum`. `/research`, `/compare`, and `/export` use generated synthetic candles and do not place orders. `/backtest` fetches public market candles from OKX.

## Command-line interface

The separate CLI remains available as:

```bash
.venv/bin/python -m app.cli run --periods 200
.venv/bin/python -m app.cli compare
.venv/bin/python -m app.cli live --symbol BTC-USDT
```
