file = open("write.txt", "w")

print(file.name)
print(file.mode)

file.close() 

print(file.closed) # check if the file is closed or not.
