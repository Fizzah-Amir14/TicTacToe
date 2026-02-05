import tkinter as tk
from tkinter import messagebox

def initialize_board():
    """Initialize the board as a 4x4 matrix of empty spaces."""
    return [[' ' for _ in range(4)] for _ in range(4)]

def check_winner(board):
    """Check if there's a winner or a tie."""
    # Check rows and columns
    for i in range(4):
        if board[i][0] == board[i][1] == board[i][2] == board[i][3] != ' ':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] == board[3][i] != ' ':
            return board[0][i]
    # Check diagonals
   
    # Check for tie
    for row in board:
        if ' ' in row:
            return None
    return 'Tie'

def update_game(row, col):
    """Handle a player's move."""
    global current_player, board, game_running
    if board[row][col] == ' ':
        board[row][col] = current_player
        buttons[row][col]['text'] = current_player
        winner = check_winner(board)
        if winner:
            game_running = False
            display_winner(winner)
        else:
            current_player = 'O' if current_player == 'X' else 'X'
            label['text'] = f"Player {current_player}'s turn"
    else:
        messagebox.showwarning("Invalid Move", "Cell already taken!")

def display_winner(winner):
    """Display the winner or tie message."""
    if winner == 'Tie':
        messagebox.showinfo("Game Over", "It's a tie!")
    else:
        messagebox.showinfo("Game Over", f"Player {winner} wins!")
    reset_game()

def reset_game():
    """Reset the game state."""
    global board, current_player, game_running
    board = initialize_board()
    current_player = 'X'
    game_running = True
    label['text'] = f"Player {current_player}'s turn"
    for r in range(4):
        for c in range(4):
            buttons[r][c]['text'] = ' '

def create_buttons():
    """Create a 4x4 grid of buttons using nested loops."""
    for r in range(4):
        for c in range(4):
            buttons[r][c] = tk.Button(frame, text=' ', font=("Arial", 24), width=5, height=2,
                                      command=lambda row=r, col=c: update_game(row, col))
            buttons[r][c].grid(row=r, column=c)

# Initialize the main window
root = tk.Tk()
root.title("Tic-Tac-Toe")

# Game variables
board = initialize_board()
current_player = 'X'
game_running = True

# Create UI elements
label = tk.Label(root, text=f"Player {current_player}'s turn", font=("Arial", 16))
label.pack()

frame = tk.Frame(root)
frame.pack()

buttons = [[None for _ in range(4)] for _ in range(4)]  # Adjusted for 4x4 grid
create_buttons()

reset_button = tk.Button(root, text="Reset Game", font=("Arial", 14), command=reset_game)
reset_button.pack()

# Run the game loop
while game_running:
    root.update_idletasks()
    root.update()
