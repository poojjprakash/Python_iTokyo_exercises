for row in range(1,39):
    for col in range(1,173):
        if(row==1 or row==38 or row==5):
            print("-",end="")
        elif(col==1 or col==172):
            print("+",end="")
        elif(col==137 or col==110 or col==82):
            print("|" ,end="")
        elif(row==3 and col==25):
            print("Board",end="")
        elif(row==3 and col==90):
            print("Jumps",end="")
        elif(row==3 and col==112):
            print("Game Info",end="")
        
                   
        else:
            print(" ",end="")
        

    print()
     