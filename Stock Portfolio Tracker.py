stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

total_investment = 0

num_stocks = int(input("How many different stocks do you own? "))

for i in range(num_stocks):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment
        print(f"{stock_name} investment: {investment}")
    else:
        print("Stock not found in price list.")

print("Total Investment Value:", total_investment)

# Optional file saving
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment: {total_investment}")

