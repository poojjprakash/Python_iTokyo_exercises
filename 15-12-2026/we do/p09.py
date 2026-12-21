phrase = input("Enter a phrase: ")

cleaned_phrase = phrase.lower().replace(" ", "")

if cleaned_phrase == "":
    print("No text entered")
else:
    reversed_phrase = cleaned_phrase[::-1]

    print("Cleaned phrase:", cleaned_phrase)

    if cleaned_phrase == reversed_phrase:
        print("Palindrome")
    else:
        print("Not a palindrome")