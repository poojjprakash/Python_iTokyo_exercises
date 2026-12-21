text1 = " Game LAB "
text2 = "game lab"

text1 = " ".join(text1.lower().split())
text2 = " ".join(text2.lower().split())

words1 = text1.split()
words2 = text2.split()

print("First phrase:", text1)
print("Second phrase:", text2)
print("First word count:", len(words1))
print("Second word count:", len(words2))
print("Are phrases equal:", text1 == text2)