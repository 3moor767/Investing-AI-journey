from screener import get_passing_tickers
from analyst import analyse

tickers = get_passing_tickers()

for ticker in tickers:
    print(ticker, analyse(ticker))