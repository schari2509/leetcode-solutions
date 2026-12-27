class Solution:

    # Time Complexity: O(cols^2 * rows) where rows = len(matrix) and cols = len(matrix[0]).
    # Space Complexity: O(rows * cols) for the row prefix sum matrix and O(rows) for the hash map.
    def numSubmatrixSumTarget(self, matrix: list[list[int]], target: int) -> int:
        rows, cols = len(matrix), len(matrix[0])

        # Compute 1D prefix sums along each row
        rowPrefix = [[0] * (cols + 1) for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                rowPrefix[r][c + 1] = rowPrefix[r][c] + matrix[r][c]

        total = 0

        # Fix column boundaries c1 and c2 to reduce the problem to 1D Subarray Sum Equals Target
        for c1 in range(cols):
            for c2 in range(c1, cols):
                prefixCounts = {0: 1}
                currentSum = 0

                for r in range(rows):
                    # Sum of cells in row r between column c1 and column c2
                    currentSum += rowPrefix[r][c2 + 1] - rowPrefix[r][c1]

                    if currentSum - target in prefixCounts:
                        total += prefixCounts[currentSum - target]

                    prefixCounts[currentSum] = prefixCounts.get(currentSum, 0) + 1

        return total
