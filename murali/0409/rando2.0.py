def print_board(board):
    print(f"\n {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} \n")

def check_win(board, player):
    # All possible winning lines (rows, columns, diagonals)
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], 
        [0, 3, 6], [1, 4, 7], [2, 5, 8], 
        [0, 4, 8], [2, 4, 6]             
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def tic_tac_toe():
    # Initialize a board with 9 empty spaces
    board = [" " for _ in range(9)]
    current_player = "X"
    
    # A game of Tic-Tac-Toe has a maximum of 9 turns
    for turn in range(9):
        print_board(board)
        
        # Loop until the player enters a valid move
        while True:
            try:
                move = int(input(f"Player {current_player}, enter a position (1-9): ")) - 1
                # Check if the spot is on the board and empty
                if 0 <= move <= 8 and board[move] == " ":
                    board[move] = current_player
                    break
                else:
                    print("Invalid move. Spot is taken or out of range. Try again.")
            except ValueError:
                print("Please enter a valid number between 1 and 9.")
                
        # Check if the current player's move won the game
        if check_win(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            return
            
        # Switch player for the next turn
        current_player = "O" if current_player == "X" else "X"
        
    print_board(board)
    print("It's a tie!")

if __name__ == "__main__":
    tic_tac_toe()