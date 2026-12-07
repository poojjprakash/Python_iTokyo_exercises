
print("Snakes and Ladders")
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

print()
print("First Player:", first_player_name)
print("Second Player:", second_player_name)

print()
print("Matchup:", first_player_name, "vs", second_player_name)

player_position = 0
computer_position = 0

print()
print("Starting positions")
print(first_player_name + ":", player_position)
print(second_player_name + ":", computer_position)

GOAL_SQUARE = 100
print("Goal square:", GOAL_SQUARE)
print("Next turn:", first_player_name)

# First round

player_roll = int(input("Enter Maya's die [1-6]: "))
old_position = player_position
player_position = player_position + player_roll
print("Maya enters:", old_position, "→", player_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

computer_roll = int(input("Enter computer die [1-6]: "))
old_position = computer_position
computer_position = computer_position + computer_roll
print("Computer enters:", old_position, "→", computer_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

# Second round

player_roll = int(input("Enter Maya's die [1-6]: "))
old_position = player_position
player_position = player_position + player_roll
print("Maya moves:", old_position, "→", player_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

computer_roll = int(input("Enter computer die [1-6]: "))
old_position = computer_position
computer_position = computer_position + computer_roll
print("Computer moves:", old_position, "→", computer_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

# Finish-rule check

print()
print("Finish-rule check")

player_position = 97
computer_position = 92

player_roll = int(input("Enter Maya's die [1-6]: "))
candidate_position = player_position + player_roll

if candidate_position > GOAL_SQUARE:
    print("Maya at", player_position, ": overshoot")

print("Positions: Maya", player_position, ", Computer", computer_position)

print()
print("Finish-rule check")

player_roll = int(input("Enter Maya's die [1-6]: "))
candidate_position = player_position + player_roll

if candidate_position == GOAL_SQUARE:
    player_position = GOAL_SQUARE
    print("Maya at", 97, ": wins at", player_position)

print("Positions: Maya", player_position, ", Computer", computer_position)

# Main game resumes

print()
print("Main game resumes")

player_position = 7
computer_position = 7

player_roll = int(input("Enter Maya's die [1-6]: "))
old_position = player_position
player_position = player_position + player_roll

print("Maya moves:", old_position, "→", player_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

computer_roll = int(input("Enter computer die [1-6]: "))
old_position = computer_position
computer_position = computer_position + computer_roll

print("Computer moves:", old_position, "→", computer_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

# One more round

player_roll = int(input("Enter Maya's die [1-6]: "))
old_position = player_position
player_position = player_position + player_roll

print("Maya moves:", old_position, "→", player_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

computer_roll = int(input("Enter computer die [1-6]: "))
old_position = computer_position
computer_position = computer_position + computer_roll

print("Computer moves:", old_position, "→", computer_position)
print("Positions: Maya", player_position, ", Computer", computer_position)

# Computer overshoot check

print()
print("Finish-rule check")

player_position = 94
computer_position = 98

computer_roll = int(input("Enter computer die [1-6]: "))

candidate_position = computer_position + computer_roll

if candidate_position > GOAL_SQUARE:
    print("Computer at", computer_position, ": overshoot")
else:
    computer_position = candidate_position
    print("Computer moves:", computer_position)

print("Positions: Maya", player_position, ", Computer", computer_position)
