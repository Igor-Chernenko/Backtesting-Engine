"""
plot.py

plot data

"""
import pandas as pd

import matplotlib.pyplot as plt

def plot_ema_data(data:pd.DataFrame, ticker:str):
    data[['Adj Close', 'EMA_0', 'EMA_1']].plot()
    plt.title(f'{ticker} Data with EMA')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.savefig('./plots/data_plot.png')

def plot_equity(data:pd.DataFrame):
    data[['Equity']].plot()
    plt.title(f'Equity tracking')
    plt.xlabel('Date')
    plt.ylabel('Equity')
    plt.savefig('./plots/equity_tracking.png')
