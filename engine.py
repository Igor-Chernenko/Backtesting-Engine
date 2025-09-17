"""
engine.py

tracks cash, holdings, equity 

"""
import pandas as pd
from datetime import datetime

from strategy import strategy

def start_engine(data: pd.DataFrame, initial_capital: float, fee_rate: float):
    data= data.copy()
    cash = initial_capital #equity able to trade
    holdings = 0
    position = "OUT_OF_MARKET"

    equity = initial_capital
    equity_tracking = []


    for date, row in data.iterrows():
        current_price = float(row['Adj Close'])
        signal = strategy(row, position)
        
        if signal == "BUY":
            holdings = cash/( current_price * ( 1 + fee_rate))
            cash = 0
            position = "IN_MARKET"
        
        if signal == "SELL":
            cash = (current_price* (1-fee_rate))*holdings
            print(cash)
            holdings = 0
            position = "OUT_OF_MARKET"
        
        equity = holdings*current_price + cash
        equity_tracking.append(equity)

    data["Equity"] = equity_tracking

    return data


