"""
strategy.py

buy sell logic

"""
import pandas as pd

def strategy(row: pd.Series, position: str):
    return ema_crossover(row, position)

def ema_crossover(row: pd.Series, position:str):
    try: 
        short_ma = float(row["EMA_0"])
        long_ma = float(row["EMA_1"])
    except (KeyError, ValueError) as e:
        raise RuntimeError(f"Failed to extract EMAs at index {row.name}: {e}")
    
    if position == "OUT_OF_MARKET" and short_ma > long_ma:
        return "BUY"
    
    if position == "IN_MARKET" and short_ma < long_ma:
        return "SELL"