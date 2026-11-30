
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = {}
total = 0

print("Welcome to Stock Portfolio Tracker!")

print("\nAvailable stocks:")
for stock in stock_prices:
    print(stock, "- Rs.", stock_prices[stock])

while True:
    stock = input("\nEnter stock name or 'done': ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found.")
        continue

    quantity = input("Enter quantity: ")

    if not quantity.isdigit() or int(quantity) <= 0:
        print("Please enter a valid quantity.")
        continue

    quantity = int(quantity)

    if stock in portfolio:
        portfolio[stock] += quantity
    else:
        portfolio[stock] = quantity

print("\nYour Portfolio:")

for stock in portfolio:
    price = stock_prices[stock]
    quantity = portfolio[stock]
    amount = price * quantity

    print(stock, quantity, "shares =", "Rs.", amount)
    total += amount

print("\nTotal Investment: Rs.", total)

with open("portfolio_report.txt", "w") as file:
    file.write("Stock Portfolio Report\n")

    for stock in portfolio:
        price = stock_prices[stock]
        quantity = portfolio[stock]
        amount = price * quantity

        file.write(f"{stock}: {quantity} shares = Rs. {amount}\n")

    file.write(f"\nTotal Investment: Rs. {total}")

print("Report saved to portfolio_report.txt")
