purchase_price = float(input("Enter purchase price per share: "))
current_price = float(input("Enter current stock price: "))
quantity = float(input("Enter quantity of stock: "))

value = (current_price - purchase_price) * quantity

print("Gain/Loss:", format(value, ".2f"))