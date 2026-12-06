import yfinance as yf
import matplotlib.pyplot as plt

data = yf.download("SPUS", period="max")
print(data.tail())
print(len(data))

data["Close"].plot()
plt.title("SPUS Closing Price")
plt.ylabel("Price in USD")
plt.show()