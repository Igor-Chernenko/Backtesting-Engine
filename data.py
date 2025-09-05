"""
data.py

Loads in data from yfinance, cleans it up, adds any moving averages

"""
from datetime import datetime
from typing import List

import yfinance as yf
import pandas as pd

def collect_data(ticker: str, start_date: datetime, end_date: datetime, periods: List[int]):
    raw_data: pd.DataFrame = yf.download(ticker, start_date, end_date, auto_adjust=False)
    if raw_data.empty:
        raise ValueError
    if periods:
        raw_data = add_ema(raw_data, periods)
    return raw_data

def add_ema(data: pd.DataFrame, periods:List[int]):
    data = data.copy()
    for _, period in enumerate(periods):
        data[f"EMA_{_}"] = data['Adj Close'].ewm(span=period, adjust=False).mean()
    return data