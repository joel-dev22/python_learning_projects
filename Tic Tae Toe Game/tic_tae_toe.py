#Tic Tae Toe Game.

#Print the Board
def print_board():
    print(f"---+---+---")
    print(f" {board[0][0]} | {board[0][1]} | {board[0][2]}")
    print("---+---+---")
    print(f" {board[1][0]} | {board[1][1]} | {board[1][2]}")
    print("---+---+---")
    print(f" {board[2][0]} | {board[2][1]} | {board[2][2]}")
    print("---+---+---")


#Checking the Winner
def check_winner(p):

    #Rows
    for row in board:
        if all(cell == p for cell in row):
            return True

    #Columns
    for col in zip(*board):
        if all(cell == p for cell in col):
            return True

    #Diagonals
    if all(board[i][i] == p for i in range(3)):
        return True

    if all(board[i][2-i] == p for i in range(3)):
        return True
    return False

while True:
    #2D list 
    board = [
        [' ', ' ', ' '],
        [' ', ' ', ' '],
        [' ', ' ', ' ']
    ]

    #Printing the empty board before the start of the game.
    print_board()

    player = 'X' 

    while True:
        while True:
            #Player 0's turn
            print(f"Player {player}'s turn.")

            #Taking inputs from user
            try:
                row = int(input("Enter row (0-2): "))
                column = int(input("Enter column (0-2): "))
            except ValueError:
                print("Enter a number between 0 and 2.")
                continue
            #Assigning the input of Player 0 to the board
            if 0 <= row <= 2 and 0 <= column <= 2:
                if board[row][column] == ' ':
                    board[row][column] = player
                    break
                else:
                    print("There is value in that space. Please choose another value")
                    continue
            else:
                print("Please enter a valid row and column number between 0 and 2.")

        #Printing the board
        print_board()

        #Checking the winner
        if check_winner(player):
            print(f"{player} won!")
            break

        #Switching between players
        if player == 'X':
            player = '0'
        else:
            player = 'X'

        #Checking whether the board is full or not
        is_empty = any(' ' in row for row in board)
        if is_empty != True:
            print("It's a draw!")
            break

    #Asking the user to play again.
    user_choice = input("Do you want to play again? (y/n): ").strip().lower()
    if user_choice != 'y':
        print("Thanks for playing the game.")
        break
        
    
