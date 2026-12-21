age = int(input("Enter your age: "))
badge_flag = int(input("Enter if you badge is flat (1 for yes, 0 for no): "))

if(badge_flag == 1):
    print("You are eligible for the badge")
else:
    if(age >= 18):
        print("You are eligible for the badge")
    else:
        print("You are not eligible for the badge")