import yfinance as yf
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

def analyse(ticker):
    news = yf.Ticker(ticker).news
    headlines = [item["content"]["title"] for item in news]
    text = "\n".join(headlines)
    prompt = ("Here are recent headlines about " + ticker + ". "
              "Start your answer with exactly one word, POSITIVE, NEGATIVE or MIXED, "
              "then give one short sentence of reasoning:\n" + text)
    response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    return response.text