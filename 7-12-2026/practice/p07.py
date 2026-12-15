a=int(input("Enter a 3 or 5 or 7 digit number: "))
b=a
count=0
sum=0
while(a%10!=0):
    count+=1
    a//=10
print(count)

if(count==3 or count==5 or count==7):
    print("The number you have entered is correct")
    while(b!=0):
        sum+=(b%10)
        b//=10
        
    print(sum)
else:
    print("You have entered incorrect number")

