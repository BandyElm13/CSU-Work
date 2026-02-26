def nQueensAll(n):
    matrix = [["." for _ in range(n)] for _ in range(n)]
    results = []
    if n < 4:
        raise ValueError
    solve(0, matrix, [], n, results)
    return results


def validate_square(row, col, matrix, n):
    for i in range(row):
        if matrix[i][col] == "q":
            return False
    new_row = row - 1
    new_coMl = col - 1
    while new_row >= 0 and new_col >= 0:
        if matrix[new_row][new_col] == "q":
            return False
        new_row -= 1
        new_col -= 1

    new_row = row - 1
    new_col = col + 1
    while new_row >= 0 and new_col < n:
        if matrix[new_row][new_col] == "q":
            return False
        new_row -= 1
        new_col += 1
    return True


def solve(row, matrix, xYPair, n, results):
    if (row == n):
        results.append(xYPair[:])
        return
    for col in range(n):
        if (validate_square(row, col, matrix, n)):
            matrix[row][col] = "q"
            xYPair.append((row, col))
            solve(row + 1, matrix, xYPair, n, results)
            matrix[row][col] = "."
            xYPair.pop()
