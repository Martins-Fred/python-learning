file = open("write.txt", "w")

lines = [
    "I love python!\n",
    "Python is awesome!\n",
    "Python is fun!\n"
]

file.writelines(lines)

file.close()

print(file.closed))