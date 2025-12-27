with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:#read our data line by line
    print("hello", line.rstrip())

