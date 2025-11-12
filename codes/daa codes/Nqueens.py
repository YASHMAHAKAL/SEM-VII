def isSafe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
        if board[i][j] == 1:
            return False

    # Check upper-right diagonal
    for i, j in zip(range(row-1, -1, -1), range(col+1, n)):
        if board[i][j] == 1:
            return False

    return True


def backtrack(board, row, n):
    if row == n:
        return True  # found one full valid placement

    for col in range(n):
        if isSafe(board, row, col, n):
            board[row][col] = 1
            if backtrack(board, row + 1, n):
                return True
            board[row][col] = 0  # backtrack
    return False


def printSolution(board, n):
    for r in board:
        print(" ".join("Q" if x else "_" for x in r))
    print()


def solveNQueens():
    n = int(input("Enter N: "))
    board = [[0]*n for _ in range(n)]
    if backtrack(board, 0, n):
        print("One valid solution:")
        printSolution(board, n)
    else:
        print("No solution found.")


# ✅ THIS LINE RUNS THE PROGRAM
if __name__ == "__main__":
    solveNQueens()

