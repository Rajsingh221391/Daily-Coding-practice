f = open("test1.txt", "r+")

data = f.readlines()
for line in data:
    print(line)
f.close()
with open("test2.txt", "w") as f:
    f.write("hello new file2")
