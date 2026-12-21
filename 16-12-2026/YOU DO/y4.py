board = []

for i in range(10):
    if i % 2 == 0:
        row = list(range(100 - i * 10, 90 - i * 10, -1))
    else:
        row = list(range(81 - (i - 1) * 10, 91 - (i - 1) * 10))
    board.append(row)

print("Outer length:", len(board))

for row in board:
    print("Inner length:", len(row))