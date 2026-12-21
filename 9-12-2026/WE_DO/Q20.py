player1_position = int(input("Enter Player 1's position (0-19): "))
player2_position = int(input("Enter Player 2's position (0-19): "))



while(player1_position < 20 and player2_position < 20):
    die_roll = int(input("Enter the die roll (1-6) for player1: "))
    player1_position += die_roll
    print("Player 1's position:", player1_position)
    if(player1_position == 20):
        print("Player 1 wins!")
        break
    die_roll = int(input("Enter the die roll (1-6) for player2: "))
    player2_position += die_roll
    print("Player 2's position:", player2_position)
    if(player2_position == 20):
        print("Player 2 wins!")
        break
   

