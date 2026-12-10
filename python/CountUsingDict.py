stringname = input("Enter some text:")

words = stringname.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print("Word frequency in the dictionary")

for word, count in frequency.items():
    print(word, ":", count)
frequency["index1"] = "start"
print(frequency)
