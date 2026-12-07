print("Snakes and Ladders")
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")
player_position = 0
computer_position = 0
print("First Player:", first_player_name)
print("Second Player:", second_player_name)
print()

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

print()
print(f"Matchup: {first_player_name} vs {second_player_name}")

print()
print("Starting positions")
print(f"{first_player_name}:{player_position}")
print(f"{second_player_name}:{computer_position}")
print("Goal square: 100")
print(f"Next turn: {first_player_name}")
print()
player_roll=int(input((f"Enter {first_player_name}'s die[1-6]:")))
print(f"{first_player_name} enters: {player_position} -> {player_roll}")
print(f"Positions: {first_player_name} {player_roll},{second_player_name} {computer_position}")

print()
computer_roll=int(input((f"Enter {second_player_name}'s die[1-6]:")))
print(f"{second_player_name} enters: {computer_position} -> {computer_roll}")
print(f"Positions: {first_player_name} {player_roll},{second_player_name} {computer_roll}")
print()
player_position=player_roll
computer_position=computer_roll
player_roll+=int(input((f"Enter {first_player_name}'s die[1-6]:")))
print(f"{first_player_name} enters: {player_position} -> {player_roll}")
print(f"Positions: {first_player_name} {player_roll},{second_player_name} {computer_position}")
print()
computer_roll+=int(input((f"Enter {second_player_name}'s die[1-6]:")))
print(f"{second_player_name} enters: {computer_position} -> {computer_roll}")
print(f"Positions: {first_player_name} {player_roll},{second_player_name} {computer_roll}")

pass

print("Finish-rule check")
#imagine that the player is at the place 94 or above

player_roll=int(input((f"Enter {first_player_name}'s die[1-6]:(you are in 97th position)")))
player_position=97
computer_position=92
if(player_roll<=3):
 print(f"{first_player_name} enters: {player_position} -> {player_roll}")
 print(f"Positions: {first_player_name} {player_roll},{second_player_name} {computer_position}")
else:
 print(f"{first_player_name} at {player_position}: overlook")
print(f"Positions: {first_player_name} {player_position},{second_player_name} {computer_position}")
print()
print("Finish-rule check")
#imagine that the player is at the place 94 or above

player_roll=int(input((f"Enter {first_player_name}'s die[1-6]:(you are in 97th position)")))
player_position=97
computer_position=92
if(player_roll<3):
 print(f"{first_player_name} enters: {player_position} -> {player_roll}")
 print(f"Positions: {first_player_name} {player_roll},{second_player_name} {computer_position}")
elif(player_roll==3):
  print(f"{first_player_name} at 97: wins at 100")
  print(f"Positions: {first_player_name} 100, {second_player_name} {computer_position}")
else:
 print(f"{first_player_name} at {player_position}: overlook")
 print(f"Positions: {first_player_name} {player_position},{second_player_name} {computer_position}")




