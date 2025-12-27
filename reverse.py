names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())#rstrip() removes double spaces/newlines/tabs

for name in sorted(names, reverse=True):
    print(f"hello, {name}")