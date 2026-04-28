# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## GitHub Repository

Repositório: https://github.com/AroldoMascarenhas/stock_dashboard

**Auto-sync:** Um hook `Stop` do Claude Code está configurado em `.claude/settings.json` para automaticamente fazer `git add`, `commit` e `push` ao GitHub ao final de cada sessão do Claude Code — sem necessidade de ação manual.

Para sincronizar manualmente:
```bash
cd c:/ProjectClaudeCode/stock_dashboard
git add .
git commit -m "mensagem"
git push
```

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py

# Run with a specific port
streamlit run app.py --server.port 8502
```

## Architecture

The app follows a 3-layer separation:

- **`data.py`** — single source of truth for ticker symbols (`TICKERS`) and brand colors (`COLORS`). `get_stock_data()` is decorated with `@st.cache_data(ttl=3600)` so Yahoo Finance is only hit once per hour per unique (selected, start, end) combination.

- **`charts.py`** — pure functions that receive `dict[str, pd.DataFrame]` and return `go.Figure`. Imports `COLORS` from `data.py`. All figures share `_base_layout()` for consistent dark-theme styling.

- **`app.py`** — Streamlit entry point. Owns sidebar state (selected tickers + date range), calls `get_stock_data`, computes KPI metrics inline, then delegates rendering to the three chart functions.

## Adding a New Ticker

1. Add the name → Yahoo Finance symbol mapping to `TICKERS` in `data.py`.
2. Add a brand color to `COLORS` in `data.py`.
3. No changes needed in `charts.py` or `app.py` — both iterate over whatever `data` dict is passed in.

## Data Shape

`get_stock_data` returns `dict[name → DataFrame]` where each DataFrame has a `DatetimeIndex` and columns from `yfinance` (`Close`, `Volume`, etc., auto-adjusted). Column values may be a single-column DataFrame instead of a Series when only one ticker is downloaded — `charts.py` calls `.squeeze()` defensively to normalize this.
