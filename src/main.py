import time
from screener import get_passing_tickers
from analyst import analyse
from trader import buy

MONTHLY_AMOUNT = 100
MAX_PICKS = 5

tickers = get_passing_tickers()

print("\n===== VERDICTS =====")
positives = []
for ticker in tickers:
    answer = analyse(ticker)
    verdict = answer.split()[0].strip(".,:*").upper()
    print(ticker, "->", verdict)
    if verdict == "POSITIVE":
        positives.append(ticker)
    time.sleep(5)

picks = positives[:MAX_PICKS]

print("\n===== PLAN =====")
if picks:
    each = MONTHLY_AMOUNT / len(picks)
    for ticker in picks:
        print("Buy", round(each, 2), "dollars of", ticker)
        buy(ticker, each)
else:
    print("No positive picks this month, so buy nothing.")