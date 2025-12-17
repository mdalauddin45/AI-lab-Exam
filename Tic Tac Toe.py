board = [' ' for _ in range(9)]

def print_board():
    print()
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print()

def print_numbered_board():
    print("\nHere's the board layout with positions:")
    print("1 | 2 | 3")
    print("---------")
    print("4 | 5 | 6")
    print("---------")
    print("7 | 8 | 9")
    print()

def check_winner(player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False

def is_draw():
    return ' ' not in board


def minimax(is_max):

    if check_winner('O'):   # Computer wins
        return 1
    if check_winner('X'):   # Human wins
        return -1
    if is_draw():           # Draw
        return 0

    if is_max:   # Computer's turn
        best = -1000
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(False)
                board[i] = ' '
                best = max(best, score)
        return best

    else:        # Human's turn
        best = 1000
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(True)
                board[i] = ' '
                best = min(best, score)
        return best
def computer_move():
    best_score = -1000
    move = 0

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i

    board[move] = 'O'

# Outer loop for playing multiple games
while True:
    board = [' ' for _ in range(9)] # Reset board for a new game
    print_numbered_board() # Show the numbered layout as demo
    print("New game started! You are 'X', Computer is 'O'.")

    # Inner loop for a single game
    while True:
        print_board()

        user_move_raw = None
        while True: # Input validation loop
            try:
                user_move_raw = int(input("Enter position (1-9): "))
                if not (1 <= user_move_raw <= 9):
                    print("Invalid position! Please enter a number between 1 and 9.")
                    continue
                user_move = user_move_raw - 1 # Adjust for 0-indexed board
                if board[user_move] != ' ':
                    print("Position already taken! Choose another.")
                    continue
                break # Valid input, exit validation loop
            except ValueError:
                print("Invalid input! Please enter a number.")
                continue

        board[user_move] = 'X'

        if check_winner('X'):
            print_board()
            print("You Win!")
            break # Break inner game loop

        if is_draw():
            print_board()
            print("Draw!")
            break # Break inner game loop

        computer_move()

        if check_winner('O'):
            print_board()
            print("Computer Wins!")
            break # Break inner game loop

        if is_draw(): # Check for draw again after computer move
            print_board()
            print("Draw!")
            break # Break inner game loop

    play_again = input("\nPlay again? (y/n): ").lower()
    if play_again != 'y':
        print("Thanks for playing!")
        break # Break outer game loop