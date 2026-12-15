# file = open("write.txt", "w")
# file.write("Learning python!")
# print(len("Learning python!"))
# file.close() 

file = open("write.txt", "w") 
result = file.write("Learning python!") 
print(result)
file.close()



print(file.closed) # check if the file is closed or not.