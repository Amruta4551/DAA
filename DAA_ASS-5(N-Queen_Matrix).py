# Q5. Design n-Queens matrix having first Queen placed. Use backtracking to place remaining
# INPUT:---

# N-Queens Problem using Backtracking
# First Queen is placed at a given position

def is_safe(board, row, col, n):
    # Check same column
    for i in range(row):
        if board[i] == col:
            return False

    # Check upper-left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i] == j:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i] == j:
            return False
        i -= 1
        j += 1

    return True


def solve(board, row, n):
    # All queens are placed
    if row == n:
        return True

    # Skip the row containing the first queen
    if board[row] != -1:
        return solve(board, row + 1, n)

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col

            if solve(board, row + 1, n):
                return True

            # Backtracking
            board[row] = -1

    return False


def print_board(board, n):
    print("\nN-Queens Solution:")

    for i in range(n):
        for j in range(n):
            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Main Program
print("N-QUEENS USING BACKTRACKING")
print("---------------------------")

n = int(input("Enter value of N: "))

first_row = int(input("Enter row of first Queen: "))
first_col = int(input("Enter column of first Queen: "))

# Convert to zero-based indexing
first_row -= 1
first_col -= 1

board = [-1] * n

# Place first Queen
board[first_row] = first_col

if solve(board, 0, n):
    print_board(board, n)
else:
    print("\nNo solution exists.")
     




# OUTPUT:----
# N-QUEENS USING BACKTRACKING
# ---------------------------
# Enter value of N: 4
# Enter row of first Queen: 1
# Enter column of first Queen: 2
# N-Queens Solution:

# . Q . .
# . . . Q
# Q . . .
# . . Q .