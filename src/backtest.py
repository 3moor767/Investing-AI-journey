import yfinance as yf

#Downloading Data
SPUS_data = yf.download("SPUS", period="max")["Close"].squeeze()
SPY_data = yf.download("SPY", period="max")["Close"].squeeze()

#Grouping data to monthly
SPUS_monthly = SPUS_data.resample("ME").last()
SPY_monthly = SPY_data.resample("ME").last()
SPY_monthly = SPY_monthly[SPY_monthly.index >= SPUS_monthly.index[0]]

#Monthly amount in USD
monthly_amount = 100

#Shares bought using this amount
SPUS_shares = (monthly_amount/SPUS_monthly).sum()
SPY_shares = (monthly_amount/SPY_monthly).sum()

#Total money invested
SPUS_invested = monthly_amount*len(SPUS_monthly)
SPY_invested = monthly_amount*len(SPY_monthly)

#Total shares multiplied with today priu
SPUS_final_values = SPUS_shares * SPUS_monthly.iloc[-1]
SPY_final_values = SPY_shares * SPY_monthly.iloc[-1]

#Return percentage calculate
SPUS_return_pct = ((SPUS_final_values/ SPUS_invested) - 1) * 100
SPY_return_pct = ((SPY_final_values/ SPY_invested) - 1) * 100

#Outputing
print("===== SPUS Data =====")
print("Final Value:", round(SPUS_final_values,2))
print("Monthly amount is", monthly_amount, "and invested is", SPUS_invested)
print("Return %:", round(SPUS_return_pct,2))
print("")
print("===== SPY =====")
print("Final Value:", round(SPY_final_values,2))
print("Monthly amount is", monthly_amount, "and invested is", SPY_invested)
print("Return %:", round(SPY_return_pct,2))