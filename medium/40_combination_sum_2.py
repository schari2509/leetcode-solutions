class Solution:

    # Time Complexity: O(2^n) worst case where n = len(candidates) (pruned by sorting and duplicate skipping).
    # Space Complexity: O(n) auxiliary space for sorting copy, recursion stack, and currentPath (excluding output).
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        sortedCandidates = sorted(candidates)
        result: list[list[int]] = []
        currentPath: list[int] = []

        def backtrack(startIndex: int, remaining: int) -> None:
            if remaining == 0:
                result.append(currentPath.copy())
                return

            for i in range(startIndex, len(sortedCandidates)):
                candidate = sortedCandidates[i]
                if i > startIndex and candidate == sortedCandidates[i - 1]:
                    continue
                if candidate > remaining:
                    break

                currentPath.append(candidate)
                backtrack(i + 1, remaining - candidate)
                currentPath.pop()

        backtrack(0, target)
        return result
