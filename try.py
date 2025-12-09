# Connect Four Game in Python

ROWS = 6
COLS = 7

# Initialize empty board
def create_board():
    return [[" " for _ in range(COLS)] for _ in range(ROWS)]

# Print the game board
def print_board(board):
    print("\n   A   B   C   D   E   F   G")
    print(" +---+---+---+---+---+---+---+")
    for row in board:
        print(" | " + " | ".join(row) + " |")
        print(" +---+---+---+---+---+---+---+")

# Drop a piece in the chosen column
def drop_piece(board, col, piece):
    for row in reversed(board):
        if row[col] == " ":
            row[col] = piece
            return True
    return False  # column full

# Check for winning condition
def check_winner(board, piece):
    # Horizontal check
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c+i] == piece for i in range(4)):
                return True
    # Vertical check
    for c in range(COLS):
        for r in range(ROWS - 3):
            if all(board[r+i][c] == piece for i in range(4)):
                return True
    # Diagonal (down-right)
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r+i][c+i] == piece for i in range(4)):
                return True
    # Diagonal (up-right)
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r-i][c+i] == piece for i in range(4)):
                return True
    return False

# Check if board is full
def is_full(board):
    return all(board[0][c] != " " for c in range(COLS))

# Main game loop
def play_game():
    board = create_board()
    game_over = False
    turn = 0  # 0 for Player 1, 1 for Player 2
    pieces = ["🔴", "🔵"]

    print("Welcome to Connect Four!")
    print_board(board)

    while not game_over:
        player = turn % 2
        piece = pieces[player]

        move = input(f"Player {player+1} ({piece}), choose column (A-G): ").upper()

        if move not in "ABCDEFG" or len(move) != 1:
            print("Invalid column. Try again!")
            continue

        col = ord(move) - ord("A")

        if not drop_piece(board, col, piece):
            print("Column full! Try another one.")
            continue

        print_board(board)

        if check_winner(board, piece):
            print(f"🎉 Player {player+1} ({piece}) wins!")
            game_over = True
        elif is_full(board):
            print("It's a draw! 😮")
            game_over = True
        else:
            turn += 1

# Run the game
if __name__ == "__main__":
    play_game()
