import csv

students = []

with open("students.csv") as file:
    reader = csv.reader(file)#csv.Dictreader(file)
    for name, home in reader:#row in
        students.append({"name": name, "home": home})#:row["name"]{ need to do name,house on student.csv }

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['home']}")