import csv

name = input("What's your name?: ")
home = input("What's your home?: ")

with open ("students.csv", "a") as file:
    writer = csv.writer(file)#.Dictwriter(file, fieldnames=["name", "home"])
    writer.writerow([name, home])#({"name": name, "home": home})