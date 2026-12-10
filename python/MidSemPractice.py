dicr = {"name": "raj", "age": 21, "marks": 20}

for item in dicr:  # will return key.
    print(item)
for value in dicr.values():  # will return value index.
    print(value)

for key, value in dicr.items():
    print(key, ":", value)

"""Write a Python program to count the frequency of each word in a given sentence using a dictionary."""
sentence = input("Enter a sentence: ")

words = sentence.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word frequency:")

for word, count in frequency.items():
    print(word, ":", count)
