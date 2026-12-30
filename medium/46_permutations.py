class Solution:

    # Time Complexity: O(n * n!) where n = len(nums); n! permutations, each copied in O(n).
    # Space Complexity: O(n) auxiliary space for recursion stack, used flags, and currentPath (excluding output).
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        result: list[list[int]] = []
        currentPath: list[int] = []
        used = [False] * n

        def backtrack() -> None:
            if len(currentPath) == n:
                result.append(currentPath.copy())
                return

            for i in range(n):
                if used[i]:
                    continue

                used[i] = True
                currentPath.append(nums[i])
                backtrack()
                currentPath.pop()
                used[i] = False

        backtrack()
        return result
