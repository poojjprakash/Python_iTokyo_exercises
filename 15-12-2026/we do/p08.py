code = input("Enter access code: ")

cleaned_code = code.strip().upper()

print("Cleaned Code:", cleaned_code)

if "LAB" in cleaned_code and "-" not in cleaned_code:
    print("Accepted")
else:
    print("Rejected")