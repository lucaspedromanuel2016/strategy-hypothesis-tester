import yfinance as yf
import pandas as pd

def get_stock_data(symbol="AAPL", period="2y", interval="1d"):
    df = yf.download(symbol, period=period, interval=interval)

    # 🔥 FIX: flatten columns if MultiIndex
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.dropna()

    # normalize column names
    df.columns = [c.lower() for c in df.columns]

    return df