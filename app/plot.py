# app/plot.py
import pandas as pd #helps reshape json into a table 
import plotly.graph_objects as go #chart library 

APP_BG = "#0d0f12"   # dark background used for chart area 
GRID   = "#2d323a"   # subtle grid for grid axes and lines 
TEXT   = "#e5e7eb"   # light text

def plot_exchange_rate(data: dict, symbol: str):
    # data is the dictionary from API & symbol the currenty i want to plot
    # JSON -> DataFrame (dates as index, one column with the symbol)
    df = pd.DataFrame(data["rates"]).T
    df.index = pd.to_datetime(df.index)
    df.columns = [symbol] # tset the columns name to the symbol ex. "EUR"
#rows(index) = dates , x - axis 
# columns(eur) = values , y - axis 
    fig = go.Figure(
        go.Scatter(
            x=df.index,
            y=df[symbol],
            mode="lines", # for single smooth line 
            line=dict(width=3), # for thicker lines 
            name=symbol,
           hovertemplate = "%{x|%Y-%m-%d}<br>" + symbol + ": %{y:.4f}<extra></extra>"
,
        )
    )
    fig.update_layout(
        title=f"{symbol} Exchange Rate Over Time",
        title_x=0.0,  # left-aligned title
        title_font=dict(size=20, color="#ffffff"),
        plot_bgcolor=APP_BG, #background inside the axes 
        paper_bgcolor=APP_BG, #background around the plot 
        xaxis_title="Date",
        yaxis_title="Exchange Rate",
        font=dict(color=TEXT),
        xaxis=dict(showgrid=True, gridcolor=GRID, zeroline=False, linecolor="#aa0f9d"),
        yaxis=dict(showgrid=True, gridcolor=GRID, zeroline=False, linecolor="#aa0f9d"),
        margin=dict(l=56, r=40, t=60, b=50), #around the plot area, in pixels
        showlegend=False,
    )
    return fig
