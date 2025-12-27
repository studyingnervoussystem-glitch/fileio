with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")#can do name, house = line.rstrip().split(",") and on print replace row ith name and house
        print(f"{row[0]} is in {row[1]}")