students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)

def get_name(student):
    return student["name"]#doing house here in name and changing to get_house will sort according to house

for student in sorted(students, key=get_name, reverse=True):#reverse=True for descending order
    print(f"{student['name']} is in {student['house']}")
