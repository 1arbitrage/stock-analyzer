#Level 1 Variables
stock = "AAPL"
price = 182.50
print(stock,"is trading at current price of",price)

#Level 2 User Input
stock = input("Enter a ticker: ")
price = float(input("Enter the current price: "))
target = float(input("Enter your target price: "))
print(stock, "has", round((target-price)/price*100,2), "% upside")

#Level 3 Conditionals
if target>=price:
    print("BUY")
elif target==price:
    print("HOLD")
else:    
    print("SELL")

#Level 4 Functions
def analyze(stock, price, target):
    upside = round((target-price)/price*100,2)
    if target > price:
        return f"{stock}: BUY - {upside}% upside"
    elif target == price:
        return f"{stock}: HOLD"
    else:
        return f"{stock}: SELL - {upside}% downside"

print(analyze("AAPL", 182.50, 100))
print(analyze("TSLA", 175, 140))
