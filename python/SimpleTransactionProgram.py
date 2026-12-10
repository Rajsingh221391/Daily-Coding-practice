prices = [120, 135, 110, 145, 130]

total = 0
n = 0
for price in prices:
    total = total + price
    n = n + 1
print(total)

average = total / n
print("Average is", average)

maxm = prices[0]
minm = prices[0]
for p in prices:
    maxm = max(maxm, p)

    minm = min(minm, p)

print("Maximum is", maxm)
print("Minimum is", minm)

for p1 in prices:
    if p1 > average:
        print(f"{p1} is greater than {average:.3f}")

print("End of program")
