def Total_Price(PriceList):
    total = 0
    for p in PriceList:
        total = total + p
    return total


def Average_Price(prices):
    total = 0
    for price in prices:
        total = total + price
    average = total / len(prices)
    return average


def Highest_Price(prices):
    maxm = prices[0]

    for p in prices:
        maxm = max(maxm, p)
    return maxm


def Lowest_Price(prices):
    minm = prices[0]
    for p in prices:
        minm = min(minm, p)
    return minm


list1 = [120, 125, 230, 345, 110]

print("Total price of your list is ", Total_Price(list1))
print("Average price of your list is ", Average_Price(list1))
print("Highest price of your list is ", Highest_Price(list1))
print("Lowest price of your list is ", Lowest_Price(list1))
