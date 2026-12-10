def calculate_total(prices, discount):
    total = 0
    for price in prices:
        total = total + price

    # Bug: subtracting discount directly instead of percentage!
    final_price = total - discount
    return final_price


cart = [100, 200, 300]
discount_percent = 10  # We want 10% off (which should be 60 off)

result = calculate_total(cart, discount_percent)
print("Final Price:", result)
