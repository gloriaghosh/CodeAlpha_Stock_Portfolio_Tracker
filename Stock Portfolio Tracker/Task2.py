import csv

def stock_portfolio_tracker():
    # Step 1: Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 135,
        "MSFT": 330,
        "AMZN": 140
    }

    portfolio = {}  # store stock name → quantity
    total_value = 0

    print("📊 Welcome to Stock Portfolio Tracker")
    print("Available stocks and prices:")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

    # Step 2: User input
    while True:
        stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

        if stock == "DONE":
            break
        if stock not in stock_prices:
            print("❌ Stock not available. Try again.")
            continue

        try:
            qty = int(input(f"Enter quantity of {stock}: "))
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        # Store quantity in portfolio
        portfolio[stock] = portfolio.get(stock, 0) + qty

    # Step 3: Calculate total investment
    print("\n📌 Portfolio Summary:")
    for stock, qty in portfolio.items():
        value = qty * stock_prices[stock]
        total_value += value
        print(f"{stock} - {qty} shares × ${stock_prices[stock]} = ${value}")

    print(f"\n💰 Total Investment Value = ${total_value}")

    # Step 4 (Optional): Save to CSV file
    save = input("\nDo you want to save the result to a CSV file? (y/n): ").lower()
    if save == "y":
        with open("portfolio.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for stock, qty in portfolio.items():
                writer.writerow([stock, qty, stock_prices[stock], qty * stock_prices[stock]])
            writer.writerow(["TOTAL", "", "", total_value])
        print("✅ Portfolio saved to 'portfolio.csv'")

# Run the tracker
stock_portfolio_tracker()
