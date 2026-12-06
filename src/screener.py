import yfinance as yf
import pandas as pd

EXCLUDED_SECTORS = ["Financial Services"]
EXCLUDED_KEYWORDS = ["alcohol", "beer", "wine", "casino", "gambling", "tobacco", "defense", "weapons", "adult"]

TICKERS = pd.read_csv("data/TidalFG_Holdings_SPUS.csv")["StockTicker"].dropna().tolist()[:30]
MAX_DEBT_RATIO = 0.33

def get_passing_tickers():
    passed = []
    for ticker in TICKERS:
        
        info = yf.Ticker(ticker).info
        sector = info.get("sector", "Unknown")
        industry = info.get("industry", "Unknown").lower()
        debt = info.get("totalDebt", 0) or 0
        market_cap = info.get("marketCap", 0) or 0
        banned = sector in EXCLUDED_SECTORS or any(word in industry for word in EXCLUDED_KEYWORDS) or market_cap == 0 or debt / market_cap > MAX_DEBT_RATIO
        print(ticker, sector, industry, "debt:", debt, "-> EXCLUDED" if banned else "-> passes")

        if not banned:
            passed.append(ticker)
    return passed