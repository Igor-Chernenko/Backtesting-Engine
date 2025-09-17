"""
metrics.py

computes results after backtest

"""
import pandas as pd
import numpy as np

def calculate_metrics(data: pd.DataFrame, initial_capital: float, risk_free_rate: float = 0.0):
    """
    Calculates and returns a dictionary of performance metrics.
    """
    df = data.copy()

    # basic metrics
    final_equity = df['Equity'].iloc[-1]
    total_return = (final_equity / initial_capital) - 1

    #Time metrics
    num_days = (df.index[-1] - df.index[0]).days
    num_years = num_days / 365.25

    # Compound Annual Growth Rate (CAGR), growth over time
    if num_years > 0:
        annualized_return = ((1 + total_return) ** (1 / num_years)) - 1
    else:
        annualized_return = total_return #if less than a year, return is not annualized

    #Volatility and Sharpe Ratio
    df['daily_return'] = df['Equity'].pct_change()

    # Annualized Volatility
    annualized_volatility = df['daily_return'].std() * np.sqrt(252)

    # Sharpe Ratio
    if annualized_volatility > 0:
        sharpe_ratio = (annualized_return - risk_free_rate) / annualized_volatility
    else:
        sharpe_ratio = 0.0

    # drawdown calculations
    df['running_max'] = df['Equity'].cummax()
    df['drawdown'] = (df['Equity'] / df['running_max']) - 1
    max_drawdown = df['drawdown'].min()

    metrics = {
        "Final Equity": f"${final_equity:,.2f}",
        "Total Return": f"{total_return:.2%}",
        "Annualized Return (CAGR)": f"{annualized_return:.2%}",
        "Annualized Volatility": f"{annualized_volatility:.2%}",
        "Sharpe Ratio": f"{sharpe_ratio:.2f}",
        "Max Drawdown": f"{max_drawdown:.2%}"
    }

    return metrics