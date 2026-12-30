class Solution:

    # Time Complexity: O(1) — fixed 9x9 board (two passes over 81 cells; O(n^2) generalized).
    # Space Complexity: O(1) — sets hold at most 9 digits at a time (O(n) generalized).
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Validate each row and column
        for i in range(9):
            rowSet = set()
            colSet = set()
            for j in range(9):
                rowCell = board[i][j]
                if rowCell != ".":
                    if rowCell in rowSet:
                        return False
                    rowSet.add(rowCell)

                colCell = board[j][i]
                if colCell != ".":
                    if colCell in colSet:
                        return False
                    colSet.add(colCell)

        # Validate each 3x3 sub-box
        for boxRow in (0, 3, 6):
            for boxCol in (0, 3, 6):
                boxSet = set()
                for r in range(boxRow, boxRow + 3):
                    for c in range(boxCol, boxCol + 3):
                        cell = board[r][c]
                        if cell == ".":
                            continue
                        if cell in boxSet:
                            return False
                        boxSet.add(cell)

        return True
