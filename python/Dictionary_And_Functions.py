def find_topper(students):
    topper = ""
    highest_mark = -1
    for name, mark in students.items():
        if mark > highest_mark:
            highest_mark = mark
            topper = name
    return topper, highest_mark


students = {"Aman": 90, "Ankit": 78, "Vaibhav": 76, "Sonam": 87, "Adityaraj Singh": 96}

print(find_topper(students))
