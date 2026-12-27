class Solution:

    # Time Complexity: O(n) where n = len(s); single pass over s and joining rows at the end.
    # Space Complexity: O(n) to store the characters distributed across rows.
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or len(s) <= numRows:
            return s

        rows = [''] * numRows
        currentRow, step = 0, 1

        for char in s:
            rows[currentRow] += char
            if currentRow == 0:
                step = 1
            elif currentRow == numRows - 1:
                step = -1
            currentRow += step

        return ''.join(rows)
