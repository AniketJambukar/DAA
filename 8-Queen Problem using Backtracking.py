# 8-Queen Problem using Backtracking

N = 8
board = [[0]*N for _ in range(N)]

# Place the first queen (example at position 0,0)
board[0][0] = 1

def is_safe(board, row, col):
    for i in range(col):
        if board[row][i] == 1:
            return False
    
    for i,j in zip(range(row,-1,-1), range(col,-1,-1)):
        if board[i][j] == 1:
            return False
    
    for i,j in zip(range(row,N,1), range(col,-1,-1)):
        if board[i][j] == 1:
            return False
    
    return True

def solve(col):
    if col >= N:
        return True
    
    for row in range(N):
        if is_safe(board, row, col):
            board[row][col] = 1
            if solve(col+1):
                return True
            board[row][col] = 0
    return False

solve(1)   # Start placing from next column (col=1)

for row in board:
    print(row)
