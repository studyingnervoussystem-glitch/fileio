name = input("What's your name?: ")

file = open("students.csv", "a") #a for append
file.write(name)
file.close()