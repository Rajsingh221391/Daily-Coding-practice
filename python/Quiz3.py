a: list[object] = [1, 2, 3, 4]
b = a
b.append(4)
a.append([5, 6])
a.remove(1)
print(a)

square = [x**2 for x in range(5)]

print(square)
number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = ["even" if x % 2 == 0 else "odd" for x in number]
print(even[9])

a2 = [1, 2]
a2.extend([3, 4])
print(len(a2))

A = [[0]] * 2
A[1].append(5)
print(A)
number.sort()
print(number[::-2])

"""
A list an ordered,mutable data set that can have duplicate values

"""
d = {"a": 10, "b": 20}
x = d.items()
d["c"] = 30

print(len(x))

d = {"x": 50, "y": 100}

for i in d:
    print(d[i])

a12 = 10
b12 = 10
print(a12 is b12)
