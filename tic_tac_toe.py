board = [" " for _ in range(9)]

def print_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("----------")

def check_winner(b):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b1, c in wins:
        if b[a] == b[b1] == b[c] and b[a] != " ":
            return b[a]

    return None

def minimax(b, is_max):
    winner = check_winner(b)

    if winner == "O":
        return 1

    if winner == "X":
        return -1

    if " " not in b:
        return 0

    if is_max:
        best = -100

        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = " "
                best = max(best, score)

        return best

    else:
        best = 100

        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = " "
                best = min(best, score)

        return best

def computer_move():
    best_score = -100
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = "O"

def play_game():
    while True:
        print_board()

        move = int(input("Enter position (1-9): ")) - 1

        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move! Try again.")
            continue

        board[move] = "X"

        if check_winner(board) == "X":
            print_board()
            print("You win!")
            break

        if " " not in board:
            print_board()
            print("Draw!")
            break

        computer_move()

        if check_winner(board) == "O":
            print_board()
            print("Computer wins!")
            break

        if " " not in board:
            print_board()
            print("Draw!")
            break

play_game()
