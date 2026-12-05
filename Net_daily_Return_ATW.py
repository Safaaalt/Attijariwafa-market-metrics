import os
import yfinance as yf
import pandas as pd
TICKER = "ATW.CS"
LOCAL_FILE = "attijariwafabank_6mo_data.csv"
if not os.path.exists(LOCAL_FILE):
    print(f"Fetching fresh 6-month historical market data for {TICKER} via yfinace...")
    data = yf.download(TICKER, period="6mo")
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    if not data.empty:
        data.to_csv(LOCAL_FILE)
        print(f"Success! Data safely cached locally to '{LOCAL_FILE}'.")
    else:
        print(f"Yahoo Finance rate-limited the request. No data downloaded.")
else:
    print(f"Local file found! Loading historical data directly from '{LOCAL_FILE}'...")
    data = pd.read_csv(LOCAL_FILE, index_col="Date", parse_dates=True)
data['Intraday_Movement'] = data['Close'] - data['Open']
best_day_idx = data['Intraday_Movement'].idxmax()
worst_day_idx = data['Intraday_movement'].idxmin()
best_day_gain = data.loc[best_day_idx, 'Intraday_Movement']
worst_day_loss = data.loc[worst_day_idx, 'Intraday_Movement']
best_date_str = best_day_idx.strftime('%Y-%m-%d')
worst_date_str = worst_day_idx.strftime('%Y-%m-%d')
print("\n" + "+"*55)
print("CASABLANCA STOCK EXCHANGE MARKET METRICS REPORT")
print(f" Asset Profile: Attijariwafa Bank({TICKER})")
print("="*55)
print(f"Single Largest Intraday Gain: +{best_day_gain:.2f} MAD on {best_date_str}")
print(f"SIngle Largest Intraday Loss: {worst_day_loss:.2f} MAD on {worst_date_str}")
print("="*55 + "\n")
print("Top 5 Highest Market Volume Trading Days:")
top_volume_days = data.sort_values(by='Volume', ascending=False).head(5)
for date, row in top_volume_days.iterrows():
    formatted_date = date.strftime('%Y-%m-%d')
    volume_count = int(row['Volume'])
    closing_price = row['CLose']
    print(f". Date: {formatted_date} | Volume: {volume_count:,} shares | Close: {closing_price:.2f} MAD")
print()
    
    
