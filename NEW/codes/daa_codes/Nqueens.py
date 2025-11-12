def isSafe(board, row, col, n):
    # Check column and diagonals only (no need to check row)
    for i in range(row):
        if (board[i][col] == 1 or 
            (col - (row - i) >= 0 and board[i][col - (row - i)] == 1) or 
            (col + (row - i) < n and board[i][col + (row - i)] == 1)):
            return False
    return True

def solve(board, row, n):
    if row == n:
        return True
    for col in range(n):
        if isSafe(board, row, col, n):
            board[row][col] = 1
            if solve(board, row + 1, n):
                return True
            board[row][col] = 0  # backtrack
    return False

def printBoard(board):
    for r in board:
        print(" ".join("Q" if c else "_" for c in r))

def nQueens():
    n = int(input("Enter N: "))
    board = [[0]*n for _ in range(n)]
    board[0][0] = 1
    print("First Queen placed at (0,0):")
    printBoard(board)
    if solve(board, 1, n):
        print("\nFinal Solution:")
        printBoard(board)
    else:
        print("No solution found.")

nQueens()
