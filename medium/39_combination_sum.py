class Solution:

    # Time Complexity: O(N^(T/M + 1)) worst case where N = len(candidates), T = target, M = min(candidates).
    # Space Complexity: O(T/M) auxiliary space for recursion stack and currentPath (excluding output).
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        sortedCandidates = sorted(candidates)
        result: list[list[int]] = []
        currentPath: list[int] = []

        def backtrack(startIndex: int, remaining: int) -> None:
            if remaining == 0:
                result.append(currentPath.copy())
                return

            for i in range(startIndex, len(sortedCandidates)):
                candidate = sortedCandidates[i]
                if candidate > remaining:
                    break

                currentPath.append(candidate)
                backtrack(i, remaining - candidate)
                currentPath.pop()

        backtrack(0, target)
        return result
