import os
from dotenv import load_dotenv
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

load_dotenv()

client = TradingClient(os.getenv("ALPACA_KEY"), os.getenv("ALPACA_SECRET"), paper=True)

def buy(ticker, dollars):
    order = MarketOrderRequest(
        symbol=ticker,
        notional=round(dollars, 2),
        side=OrderSide.BUY,
        time_in_force=TimeInForce.DAY,
    )
    result = client.submit_order(order)
    print("Paper order placed:", ticker, dollars, "dollars")
    return result

if __name__ == "__main__":
    account = client.get_account()
    print("Paper account cash:", account.cash)