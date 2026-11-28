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

# print(empty_squares(board))

# print_board(board)

win_lines=[
       (0,1,2),(3,4,5),(6,7,8),
       (0,3,6),(1,4,7),(2,5,8),
       (0,4,8),(2,4,6)
    
]

def winner(board):
    for a,b,c in win_lines:
       if board[a] == board[b] == board[c] and board[a] != " ":
           return board[a]
    return None   