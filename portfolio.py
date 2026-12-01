
import csv
from datetime import datetime

# Dictionary to store stock prices
stock_prices = {
    "AAPL": 180,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190,
    "TSLA": 250
}

portfolio = []


def add_stock():

    ticker = input("\nEnter stock ticker: ").upper()

    if ticker not in stock_prices:
        print("Stock not found in dataset!")
        return

    try:
        buy_price = float(input("Enter buying price: "))
        quantity = int(input("Enter number of shares: "))

        if buy_price <= 0 or quantity <= 0:
            print("Price and quantity must be greater than zero!")
            return

        current_price = stock_prices[ticker]

        invested = buy_price * quantity
        current_value = current_price * quantity

        gain_loss = current_value - invested

        percentage = (gain_loss / invested) * 100

        stock = {
            "Ticker": ticker,
            "Buy Price": buy_price,
            "Current Price": current_price,
            "Quantity": quantity,
            "Invested": invested,
            "Current Value": current_value,
            "Gain/Loss": gain_loss,
            "Percentage": percentage
        }

        portfolio.append(stock)

        print("\nStock added successfully!")

    except ValueError:
        print("Please enter valid numeric values!")


def calculate_portfolio():

    if not portfolio:
        print("\nPortfolio is empty!")
        return

    total_invested = 0
    total_value = 0

    print("\n========== PORTFOLIO SUMMARY ==========")

    print(
        f"{'Ticker':<10}"
        f"{'Buy Price':<12}"
        f"{'Current':<12}"
        f"{'Shares':<10}"
        f"{'Gain/Loss':<12}"
        f"{'Gain %':<10}"
    )

    print("-" * 66)

    for stock in portfolio:

        print(
            f"{stock['Ticker']:<10}"
            f"{stock['Buy Price']:<12.2f}"
            f"{stock['Current Price']:<12.2f}"
            f"{stock['Quantity']:<10}"
            f"{stock['Gain/Loss']:<12.2f}"
            f"{stock['Percentage']:<10.2f}"
        )

        total_invested += stock["Invested"]
        total_value += stock["Current Value"]

    total_gain = total_value - total_invested

    total_percentage = (total_gain / total_invested) * 100

    print("-" * 66)

    print("\nTotal Invested Capital:", round(total_invested, 2))
    print("Total Portfolio Value:", round(total_value, 2))
    print("Total Gain/Loss:", round(total_gain, 2))
    print("Overall Gain/Loss Percentage:", round(total_percentage, 2), "%")


def save_to_csv():

    if not portfolio:
        print("\nNo data available to save!")
        return

    filename = "portfolio_summary.csv"

    fieldnames = [
        "Ticker",
        "Buy Price",
        "Current Price",
        "Quantity",
        "Invested",
        "Current Value",
        "Gain/Loss",
        "Percentage",
        "Date"
    ]

    try:
        with open(filename, "w", newline="") as file:

            writer = csv.DictWriter(
                file, fieldnames=fieldnames
            )

            writer.writeheader()

            for stock in portfolio:

                data = stock.copy()
                data["Date"] = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                writer.writerow(data)

        print("\nPortfolio summary saved to CSV successfully!")

    except OSError as error:
        print("Error saving file:", error)


# Main Program

def main():

    while True:

        print("\n===================================")
        print(" STOCK PORTFOLIO PERFORMANCE TRACKER")
        print("===================================")

        print("1. Add Stock")
        print("2. Calculate Portfolio Performance")
        print("3. Save Portfolio to CSV")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_stock()

        elif choice == "2":
            calculate_portfolio()

        elif choice == "3":
            save_to_csv()

        elif choice == "4":
            print("\nThank you for using Portfolio Tracker!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
