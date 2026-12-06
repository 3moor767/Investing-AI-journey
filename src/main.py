from screener import get_passing_tickers
from analyst import analyse

tickers = get_passing_tickers()

print("\n===== VERDICTS =====")
for ticker in tickers:
    answer = analyse(ticker)
    verdict = answer.split()[0].strip(".,:*").upper()
    print(ticker, "->", verdict)