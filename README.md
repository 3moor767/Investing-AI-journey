# Investing AI Journey

A Python project building an AI-powered investing assistant, from data and backtesting to paper trading.

## What it does

1. Screens the holdings of a fund against sector and debt-ratio filters
2. Fetches recent news headlines for each stock that passes
3. Asks an AI model (Gemini) for a one-word verdict on the news
4. Builds a monthly plan from the positive picks and places paper orders through Alpaca
5. Runs automatically three times a week using GitHub Actions

## Backtest result

Buying $100 a month since December 2019: the screened fund returned about 75%, compared with about 66% for an S&P 500 fund. This is one time period, not a prediction.

## Roadmap

- [x] Stage 1: Download and chart historical price data
- [x] Stage 2: Build a stock screener with sector and financial filters
- [x] Stage 3: Backtest simple strategies against an index
- [x] Stage 4: Add an AI layer that reads news and explains picks
- [x] Stage 5a: Paper trading with Alpaca
- [ ] Stage 5b: Results dashboard

## How to run

1. Create and activate a virtual environment
2. Install the libraries: `python -m pip install yfinance pandas matplotlib python-dotenv google-genai alpaca-py`
3. Create a `.env` file with GEMINI_API_KEY, ALPACA_KEY and ALPACA_SECRET
4. Run `python src/main.py`

## Disclaimer

This is a learning project that uses paper trading with fake money. It is not financial advice.