# file = open("coding.txt", "r")
# content = file.read()
# print(content)
# file.close()

with open("student.txt", "r") as file:
    print(file.readline()) # readline() reads one line at a time from the file.
    print(file.readline())
    print(file.readline())
    print(file.readline())

