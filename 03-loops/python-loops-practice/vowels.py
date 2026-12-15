word = "education"

vowels = 0

for letter in word:
    if letter.lower() in "aeiou":
        vowels += 1

print("number of vowels:", vowels)

