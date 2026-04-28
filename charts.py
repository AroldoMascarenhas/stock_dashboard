import plotly.graph_objects as go
import pandas as pd
from data import COLORS


def _base_layout(title: str) -> dict:
    return dict(
        title=title,
        template="plotly_dark",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=40, r=20, t=60, b=40),
    )


def price_chart(data: dict[str, pd.DataFrame]) -> go.Figure:
    fig = go.Figure()
    for name, df in data.items():
        close = df["Close"]
        if hasattr(close, "squeeze"):
            close = close.squeeze()
        fig.add_trace(go.Scatter(
            x=df.index,
            y=close,
            name=name,
            line=dict(color=COLORS[name], width=2),
            hovertemplate="%{y:.2f} R$<extra>" + name + "</extra>",
        ))
    fig.update_layout(**_base_layout("Cotação — Preço de Fechamento (R$)"))
    fig.update_yaxes(title_text="Preço (R$)")
    return fig


def performance_chart(data: dict[str, pd.DataFrame]) -> go.Figure:
    fig = go.Figure()
    for name, df in data.items():
        close = df["Close"]
        if hasattr(close, "squeeze"):
            close = close.squeeze()
        perf = (close / close.iloc[0] - 1) * 100
        fig.add_trace(go.Scatter(
            x=df.index,
            y=perf,
            name=name,
            line=dict(color=COLORS[name], width=2),
            hovertemplate="%{y:.2f}%<extra>" + name + "</extra>",
        ))
    fig.add_hline(y=0, line_dash="dot", line_color="gray", opacity=0.5)
    fig.update_layout(**_base_layout("Performance Acumulada (%) — Base 0% em Jan/2025"))
    fig.update_yaxes(title_text="Retorno (%)")
    return fig


def volume_chart(data: dict[str, pd.DataFrame]) -> go.Figure:
    fig = go.Figure()
    for name, df in data.items():
        volume = df["Volume"]
        if hasattr(volume, "squeeze"):
            volume = volume.squeeze()
        fig.add_trace(go.Bar(
            x=df.index,
            y=volume,
            name=name,
            marker_color=COLORS[name],
            opacity=0.7,
            hovertemplate="%{y:,.0f}<extra>" + name + "</extra>",
        ))
    fig.update_layout(**_base_layout("Volume Negociado"))
    fig.update_layout(barmode="group")
    fig.update_yaxes(title_text="Volume")
    return fig
