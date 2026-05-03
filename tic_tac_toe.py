board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def print_board():
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(player):
    for row in board:
        if row[0] == player and row[1] == player and row[2] == player:
            return True

    for col in range(3):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player:
            return True

    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True

    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True

    return False

player = "X"
winner = False

for turn in range(9):
    print_board()
    print("Player", player)

    row = int(input("Enter row (0-2): "))
    col = int(input("Enter column (0-2): "))

    if board[row][col] != " ":
        print("That spot is taken. Try again.")
        continue

    board[row][col] = player

    if check_winner(player):
        print_board()
        print("Player", player, "wins!")
        winner = True
        break

    if player == "X":
        player = "O"
    else:
        player = "X"

if not winner:
    print_board()
    print("It's a tie!")