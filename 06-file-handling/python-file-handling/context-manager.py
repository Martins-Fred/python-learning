# context manager is used to manage resources like file streams. It automatically takes care of closing the file after its suite finishes, even if an exception is raised at some point.

with open("student.txt", "r") as file: # context manager
    data = file.read()
    print(data)

print(file.closed)