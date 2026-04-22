print("---- N-Queens Problem ----")

N = int(input("Enter value of N: "))

def is_safe(board, row, col):
    for i in range(col):
        if board[i] == row or \
           board[i] - i == row - col or \
           board[i] + i == row + col:
            return False
    return True

def solve(col, board):
    if col == N:
        print("Solution:", board)
        return True

    for row in range(N):
        if is_safe(board, row, col):
            board[col] = row
            if solve(col + 1, board):
                return True
    return False

board = [-1] * N

if not solve(0, board):
    print("No solution found")