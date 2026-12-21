board = []

for i in range(10):
    if i % 2 == 0:
        row = list(range(100 - i * 10, 90 - i * 10, -1))
    else:
        row = list(range(81 - (i - 1) * 10, 91 - (i - 1) * 10))
    board.append(row)

flat_board = []

for row in board:
    for value in row:
        flat_board.append(value)

print("Flattened count:", len(flat_board))
print("Unique count:", len(set(flat_board)))