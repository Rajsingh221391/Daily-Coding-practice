def calculate(operation, value):
    return operation(value)


square = lambda x: x * x
result = calculate(square, 10)
print(result)

# we can pass lambda function directly

result2 = calculate(lambda x: x**3, 10)
print(result2)
