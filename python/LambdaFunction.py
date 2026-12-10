companies = {"TCS": 3800, "Infosys": 1750, "Wipro": 550, "Reliance": 1450, "HDFC": 1650}

result = lambda prices: "Good Stock" if prices >= 1000 else "Bad Stock"
check_price = lambda prices: prices > 1500
incremented_stock = lambda prices: prices * 1.05

print("------------------------------")
for name, prices in companies.items():
    print(name, result(prices))
    print(name, check_price(prices))
    print(name, "incremented Stock Price:", incremented_stock(prices))
    print("------------------------------")
