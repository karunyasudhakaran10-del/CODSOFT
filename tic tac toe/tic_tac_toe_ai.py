import math

# Initialize the board
board = [" " for _ in range(9)]

HUMAN = "X"
AI = "O"

# Print the board
def print_board():
    print()
    for i in range(3):
        print(" | ".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("--+---+--")
    print()

# Check for a winner
def check_winner(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

# Check for draw
def is_draw():
    return " " not in board

# Minimax algorithm
def minimax(is_maximizing):
    if check_winner(AI):
        return 1
    if check_winner(HUMAN):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = AI
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = HUMAN
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    best_score = -math.inf
    move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = AI

# Human move
def human_move():
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if board[move] == " ":
                board[move] = HUMAN
                break
            else:
                print("That spot is taken!")
        except (ValueError, IndexError):
            print("Invalid input. Choose 1-9.")

# Main game loop
def play_game():
    print("TIC-TAC-TOE")
    print("You are X, AI is O")
    print("Positions:")
    print("1 | 2 | 3")
    print("--+---+--")
    print("4 | 5 | 6")
    print("--+---+--")
    print("7 | 8 | 9")

    print_board()

    while True:
        human_move()
        print_board()
        if check_winner(HUMAN):
            print("🎉 You win!")
            break
        if is_draw():
            print("🤝 It's a draw!")
            break

        ai_move()
        print("AI moved:")
        print_board()
        if check_winner(AI):
            print("😈 AI wins!")
            break
        if is_draw():
            print("🤝 It's a draw!")
            break

# Run the game
play_game()
