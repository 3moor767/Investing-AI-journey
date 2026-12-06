import yfinance as yf

stock = yf.Ticker("AAPL")
news = stock.news

for item in news:
    print(item["content"]["title"])