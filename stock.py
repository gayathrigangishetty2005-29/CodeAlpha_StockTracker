stock_prices = {
    "apple": 150,
    "tesla": 700,
    "google": 2800,
    "amazon": 3300
}

total_value = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or 'done' to finish): ").lower()

    if stock == "done":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        value = stock_prices[stock] * quantity
        total_value += value
        print(f"Added {stock} worth {value}")
    else:
        print("Stock not found in list")

print("Total Investment Value:", total_value)