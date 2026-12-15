player1startingposition=0
player2startingposition=0
turnvalue=0
player1position=0
player2position=0
while(player1position<=100 or player2position<=100):
    if(turnvalue%2==0):
        print("Player 1 turn")
        dievalue=int(input("Enter a value:"))
        print("Current position of player 1: ",player1position)
        if(dievalue==1):
            player1position+=dievalue
            print("Current position of player 1: ",player1position)
            
        turnvalue+=1
    else:
        print("Player 2 turn")
        dievalue=int(input("Enter a value:"))
        print("Current position of player 2: ",player2position)
        if(dievalue==1):
                player2position+=dievalue
                print("Current position of player 2: ",player2position)
        turnvalue+=1