# 1. Read the complete file

file = open("task.txt", "r")
print(file.read())
file.close()

# 2. Read the first line

file = open("task.txt", "r")
print(file.readline())
file.close()

# 3. Read all lines as a list

file = open("task.txt", "r")
print(file.readlines())
file.close()

# 4. Print every line using a loop

file = open("task.txt", "r")
for line in file:
    print(line.strip())
file.close()

# 5. Print the first three characters

file = open("task.txt", "r")
print(file.read(3))
file.close()



