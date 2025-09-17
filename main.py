"""
main.py

Processes Config, starts run

"""
import json
from datetime import datetime

from data import collect_data
from engine import start_engine
from plots import plot_ema_data, plot_equity
from metrics import calculate_metrics

with open("config.json") as file:
    config:dict = json.load(file)

start_date = datetime.strptime(config["start_date"], "%Y-%m-%d")
end_date = datetime.strptime(config["end_date"], "%Y-%m-%d")

try:
    data = collect_data(config["ticker"], start_date, end_date, config["moving_averages"])
except(ValueError):
    print("Error in retrieving stock, check Ticker")
    data = None

complete_data = start_engine(data, config["initial_capital"], config["fee_rate"])
plot_ema_data(complete_data, config["ticker"])
plot_equity(complete_data)
print(calculate_metrics(complete_data, config["initial_capital"] ))