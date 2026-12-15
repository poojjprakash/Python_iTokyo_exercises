n=int(input("Enter the number of values: "))
for row in range(0,n):
    for col in range(0,n):
        if(row==col or row+col==n-1):
            print("*",end=" ")
        else:
            print("#" ,end=" ")
    print()