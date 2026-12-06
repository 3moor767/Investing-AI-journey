import yfinance as yf

data = yf.download("SPUS", period="max")["Close"].squeeze()
monthly = data.resample("ME").last()

monthly_amount = 100
shares = (monthly_amount / monthly).sum()
invested = monthly_amount * len(monthly)
final_value = shares * monthly.iloc[-1]

print("Months:", len(monthly))
print("Total invested:", round(invested, 2))
print("Final value:", round(final_value, 2))
print("Return %:", round((final_value / invested - 1) * 100, 2))