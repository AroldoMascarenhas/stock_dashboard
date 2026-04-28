import yfinance as yf
import pandas as pd
import streamlit as st

TICKERS = {
    "Petrobras": "PETR4.SA",
    "Itaú": "ITUB4.SA",
    "Vale": "VALE3.SA",
}

COLORS = {
    "Petrobras": "#009B3A",
    "Itaú": "#003B7A",
    "Vale": "#0066CC",
}


@st.cache_data(ttl=3600)
def get_stock_data(selected: list[str], start: str, end: str) -> dict[str, pd.DataFrame]:
    result = {}
    for name in selected:
        ticker = TICKERS[name]
        df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
        if not df.empty:
            df.index = pd.to_datetime(df.index)
            result[name] = df
    return result
