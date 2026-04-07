ticker = input("Enter stock ticker: ")
shares = float(input("Enter number of shares: "))
price = float(input("Enter cost per share: "))

investment = shares * price

print("Amount invested:", format(investment, ".2f"))