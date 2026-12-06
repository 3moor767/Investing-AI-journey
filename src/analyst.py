import yfinance as yf
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

ticker = "AAPL"
new = yf.Ticker(ticker).news

headlines = [item["content"]["title"] for item in new]
text ="\n".join(headlines)

prompt = "Here are recent headlines about " + ticker + ". In three short sentences, say whether the news looks positive, negative or mixed, and why:\n" + text
response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
print(response.text)