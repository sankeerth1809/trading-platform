from unittest import result
import yfinance as yf
import pandas as pd


def fetch_market_data(symbol: str, period: str = "6mo"):
    data = yf.download(symbol, period=period)

    # FIX: flatten multi-index columns
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data.reset_index(inplace=True)

    data["Date"] = data["Date"].astype(str)

    result = []

    for _, row in data.iterrows():
        result.append({
            "time": row["Date"],
            "open": float(row["Open"]),
            "high": float(row["High"]),
            "low": float(row["Low"]),
            "close": float(row["Close"]),
            "volume": int(row["Volume"]),
        })

    return result


