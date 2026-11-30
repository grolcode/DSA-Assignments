
def find_empty(g):
    for r in range(9):
        for c in range(9):
            if g[r][c] == 0:
                return r, c
    return None


def is_valid(g, r, c, num):
    if num in g[r]:
        return False

    for i in range(9):
        if g[i][c] == num:
            return False

    br = 3 * (r // 3)
    bc = 3 * (c // 3)

    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if g[i][j] == num:
                return False

    return True


def solve_sudoku(g):
    spot = find_empty(g)

    if spot is None:
        return True

    r, c = spot

    for num in range(1, 10):
        if is_valid(g, r, c, num):
            g[r][c] = num

            if solve_sudoku(g):
                return True

            g[r][c] = 0

    return False


puzzle = [
    "530070000",
    "600195000",
    "098000060",
    "800060003",
    "400803001",
    "700020006",
    "060000280",
    "000419005",
    "000080079"
]

grid = [[int(ch) for ch in row] for row in puzzle]

print("Solved:", solve_sudoku(grid))

for row in grid:
    print(" ".join(map(str, row)))
