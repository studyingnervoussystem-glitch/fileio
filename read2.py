with open("names.txt", "r") as file:
    for line in file:#for iterating no need to read as in read.py, read our data line by line
        print("hello", line.rstrip())