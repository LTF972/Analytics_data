# Stock Dashboard Project

School project for data analytics. The app downloads stock prices from Yahoo Finance and shows them in charts.

## How to run

**With the .exe (easiest):**
1. Go to the `dist` folder
2. Double-click `StockDashboard.exe`
3. Type a ticker like `TSLA` or `AAPL`
4. Type a period like `6mo` or `2y` (or just press Enter for 1 year)
5. Charts will open in a new window

**With Python:**
```
pip install -r requirements.txt
python main.py
```

You need internet to download the data. CSV files are saved in the `data` folder.

## Files in the project

- `main.py` — starts the program, asks the user for ticker and period
- `get_data.py` — downloads data with yfinance and saves it as CSV
- `clean_csv.py` — cleans the CSV file and adds useful columns
- `dashboard.py` — makes the 6 charts with matplotlib and seaborn
- `data/` — folder where CSV files are stored

## What the code does (step by step)

1. User enters a stock ticker and a time period
2. `get_data.py` downloads the prices from Yahoo Finance
3. The data is saved in `data/TICKER.csv`
4. `clean_csv.py` fixes the file: removes bad rows, adds `daily_return` (price change per day) and `range` (high - low)
5. `dashboard.py` reads the CSV and shows 6 graphs:
   - close price
   - volume
   - daily returns
   - distribution of returns
   - daily range (high - low)
   - moving averages (20 and 50 days)

## Libraries used

pandas, yfinance, matplotlib, seaborn 

## Author

BALTHAZAR — Data Analytics 202608050
