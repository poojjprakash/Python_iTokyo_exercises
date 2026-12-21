message = "Lab 3: OK!"

letters = 0
digits = 0
spaces = 0
others = 0

for i in message:
    if i.isalpha():
        letters += 1
    elif i.isdigit():
        digits += 1
    elif i == " ":
        spaces += 1
    else:
        others += 1

print("Letters:", letters)
print("Digits:", digits)
print("Spaces:", spaces)
print("Other symbols:", others)
print("Message without spaces:", message.replace(" ", ""))