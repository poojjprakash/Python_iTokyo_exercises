age=int(input("Enter age:"))
badge=int(input("Enter badge:"))
if(badge==0):
    print("Badge required")
else:
    if(age>=18):
        print("access granted")
    else:
        print("Age requirement not met")
