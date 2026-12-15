n=int(input("Enter a number for matrix: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==j):
            
            print(end="  ")
            continue
        else:
            print("@",end="  ")
       
    print()
    
