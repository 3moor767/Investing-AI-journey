import yfinance as yf

data = yf.download("SPUS", period="max")["Close"].squeeze()
monthly = data.resample("ME").last()

spy = yf.download("SPY", period="max")["Close"].squeeze()
spy_monthly = spy.resample("ME").last()
spy_monthly = spy_monthly[spy_monthly.index >= monthly.index[0]]


monthly_amount = 100
shares = (monthly_amount / monthly).sum()
invested = monthly_amount * len(monthly)
final_value = shares * monthly.iloc[-1]

print("Months:", len(monthly))
print("Total invested:", round(invested, 2))
print("Final value:", round(final_value, 2))
print("Return %:", round((final_value / invested - 1) * 100, 2))

spy_shares = (monthly_amount / spy_monthly).sum()
spy_final = spy_shares * spy_monthly.iloc[-1]
spy_invested = monthly_amount * len(spy_monthly)

print("SPY final value:", round(spy_final, 2))
print("SPY return %:", round((spy_final / spy_invested - 1) * 100, 2))