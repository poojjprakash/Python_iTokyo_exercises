board = []

for i in range(10):
    if i % 2 == 0:
        row = list(range(100 - i * 10, 90 - i * 10, -1))
    else:
        row = list(range(81 - (i - 1) * 10, 91 - (i - 1) * 10))
    board.append(row)

print("Row 4:", board[4])
print("Row 5:", board[5])