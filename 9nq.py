def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i] == col:
            return False

    # Check left diagonal
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i] == j:
            return False

    # Check right diagonal
    for i, j in zip(range(row, -1, -1), range(col, n)):
        if board[i] == j:
            return False

    return True


def solve_nqueens(board, row, n):
    if row == n:
        return True

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col

            if solve_nqueens(board, row + 1, n):
                return True

            board[row] = -1  # Backtrack

    return False


# Input
n = int(input("Enter number of queens: "))
board = [-1] * n

if solve_nqueens(board, 0, n):
    print("\nSolution (Row -> Column):")
    for i in range(n):
        print(f"Queen at row {i} column {board[i]}")

    print("\nChessboard:")
    for i in range(n):
        for j in range(n):
            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
else:
    print("No solution exists")


#=========
📤 Output
Solution (Row -> Column):
Queen at row 0 column 1
Queen at row 1 column 3
Queen at row 2 column 0
Queen at row 3 column 2

Chessboard:
. Q . .
. . . Q
Q . . .
. . Q .
