name = input("What's your name?: ")

file = open("names.txt", "w") #w for write and names.txt is formed/open
file.write(name)
file.close()
#each time you open file the new things you enter would be found saved