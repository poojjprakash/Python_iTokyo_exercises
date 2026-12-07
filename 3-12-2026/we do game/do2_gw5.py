#This is the title of the game
game_title="Snakes and Ladders\nTwo players race to square 100"
print(game_title)
#Getting the names of the user
first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
#Initializing the player position to zero
player_position=0
computer_position=0
#Getting the roll value from the player1
player_die_value=int(input("Enter player die[1-6]: "))
print("Player roll: ",player_die_value)
#Getting the roll value from the player2
computer_die_value=int(input(f"Enter {second_player_name} die[1-6]:"))
print(f"{second_player_name} roll: ",computer_die_value)
print("\n")
#Displaying the information
print("Setup and rolls")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
print("Player roll: ",player_die_value)
print(f"{second_player_name} roll: ",computer_die_value)
