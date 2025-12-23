import yfinance as yf
import pandas as pd
import os

# Creating Directory of EOD Stocks
os.makedirs("EOD", exist_ok=True)

# Load NSE Equity Symbol

equity_details = pd.read_csv("EQUITY_L.csv")

# Load through each symbol
for name in equity_details.SYMBOL :
    try:
        print(f"Fatching data for {name}")
        data = yf.download(f"{name}.NS", period='20y')
        if not data.empty:
            data.to_csv(f"./EOD/{name}.csv")
        else:
            print(f"No data for {name}")
    except Exception as e:
        print(f"{name} ===> {e}")