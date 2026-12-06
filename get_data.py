import yfinance as yf

data = yf.download("SPUS", period="max")
print(data.tail())
print(len(data))