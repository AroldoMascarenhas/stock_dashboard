import streamlit as st
import pandas as pd
from datetime import date
from data import get_stock_data, TICKERS, COLORS
from charts import price_chart, performance_chart, volume_chart

st.set_page_config(page_title="Ações 2025", page_icon="📈", layout="wide")

st.title("📈 Dashboard de Ações — 2025")
st.caption("Petrobras (PETR4) · Itaú (ITUB4) · Vale (VALE3)")

# --- Sidebar ---
with st.sidebar:
    st.header("Filtros")
    selected = [
        name for name in TICKERS
        if st.checkbox(name, value=True, key=name)
    ]

    st.divider()
    start_date = st.date_input("Data início", value=date(2025, 1, 2), min_value=date(2025, 1, 2), max_value=date(2025, 12, 31))
    end_date = st.date_input("Data fim", value=min(date.today(), date(2025, 12, 31)), min_value=date(2025, 1, 2), max_value=date(2025, 12, 31))

if not selected:
    st.warning("Selecione ao menos uma ação na barra lateral.")
    st.stop()

if start_date >= end_date:
    st.error("A data de início deve ser anterior à data fim.")
    st.stop()

with st.spinner("Carregando dados..."):
    data = get_stock_data(selected, str(start_date), str(end_date))

if not data:
    st.error("Não foi possível carregar os dados. Verifique sua conexão.")
    st.stop()

# --- KPIs ---
st.subheader("Resumo do Período")
cols = st.columns(len(data))
for col, (name, df) in zip(cols, data.items()):
    close = df["Close"]
    if hasattr(close, "squeeze"):
        close = close.squeeze()
    preco_inicial = close.iloc[0]
    preco_atual = close.iloc[-1]
    variacao = (preco_atual / preco_inicial - 1) * 100
    maior_alta = ((close.max() / preco_inicial) - 1) * 100
    maior_queda = ((close.min() / preco_inicial) - 1) * 100
    sinal = "+" if variacao >= 0 else ""
    cor = "normal" if variacao >= 0 else "inverse"
    with col:
        st.markdown(f"**{name}**")
        st.metric("Variação no período", f"{sinal}{variacao:.2f}%", delta=f"{sinal}{variacao:.2f}%", delta_color=cor)
        st.caption(f"Inicial: R$ {preco_inicial:.2f} → Atual: R$ {preco_atual:.2f}")
        st.caption(f"Maior alta: +{maior_alta:.2f}% | Maior queda: {maior_queda:.2f}%")

st.divider()

# --- Gráficos ---
st.subheader("Cotação (Preço de Fechamento)")
st.plotly_chart(price_chart(data), use_container_width=True)

st.subheader("Performance Acumulada (%)")
st.plotly_chart(performance_chart(data), use_container_width=True)

st.subheader("Volume Negociado")
st.plotly_chart(volume_chart(data), use_container_width=True)

st.caption("Dados: Yahoo Finance via yfinance · Atualizado a cada 1h")
