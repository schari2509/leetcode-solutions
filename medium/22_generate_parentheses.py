class Solution:

    def dfs(self, openCount: int, closeCount: int, n: int, path: str, ans: list[str]) -> None:
        if openCount == n and closeCount == n:
            ans.append(path)
            return

        if openCount < n:
            self.dfs(openCount + 1, closeCount, n, path + '(', ans)
        if closeCount < openCount:
            self.dfs(openCount, closeCount + 1, n, path + ')', ans)

    # Time Complexity: O(4^n / sqrt(n)) — the n-th Catalan number of valid strings, each of length 2n.
    # Space Complexity: O(n) auxiliary recursion depth (O(4^n / sqrt(n) * n) including the output list).
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []
        self.dfs(0, 0, n, '', ans)
        return ans
