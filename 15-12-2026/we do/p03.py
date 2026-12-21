text = input("Enter a string: ")

vowels = 0
consonants = 0

for i in text:
    if i.isalpha():
        if i.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)