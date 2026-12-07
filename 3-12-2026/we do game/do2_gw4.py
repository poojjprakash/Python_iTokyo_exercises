game_title="Snakes and Ladders\nTwo players race to square 100"
print(game_title)
first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
player_position=0
player_die_value=int(input("Enter player die[1-6]: "))
print("Player roll: ",player_die_value)
computer_position=0
computer_die_value=int(input(f"Enter {second_player_name} die[1-6]:"))
print(f"{second_player_name} roll: ",computer_die_value)
