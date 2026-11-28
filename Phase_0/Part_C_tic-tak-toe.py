#making tic tac toe board
board=[" "," "," ",
       " "," "," ",
       " "," "," ",]

board[4] = "X"
board[0] = "O"

def print_board(board):
    print(board[0], '|', board[1],'|',board[2])
    print("--+--+--")
    print(board[3],"|",board[4],"|",board[5])
    print("--+--+--")
    print(board[6],"|",board[7],"|",board[8])




def empty_squares(board):
    result = []
    for i in range(9):
        if board[i]==" ":
            result.append(i)        
    return result

print(empty_squares(board))

print_board(board)