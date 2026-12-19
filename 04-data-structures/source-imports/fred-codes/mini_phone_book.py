names = ["john", "tom", "james"]
phonebook = {"john": "0798653", "tom": "988766", "james": "09875"}

for name in names:
    print(name, phonebook[name])

names.append("fred")
phonebook["fred"] = "07123456"
# This stores names and phone numbers in a dictionary. It allows you to add new entries and retrieve phone numbers by name. 
# It demonstrates the use of lists and dictionaries using .append() to add new names to the list and square brackets [] to add new entries to the dictionary
