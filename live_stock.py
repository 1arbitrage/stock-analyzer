import yfinance as yf

ticker = input("Enter a ticker: ")
stock = yf.Ticker(ticker)
price = stock.info["currentPrice"]
name = stock.info["shortName"]

print(f"{name} ({ticker.upper()}) is currently trading at ${price}")

target = float(input("Enter your target price: "))
upside = round(((target-price)/price) * 100, 2)

if target > price:
    print(f"BUY - {upside}% upside")
elif target == price:
    print(f"HOLD")
else:
    print(f"SELL - {upside}% downside")


