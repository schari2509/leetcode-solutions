class Solution:

    # Time Complexity: O(n * L) where L is the length of the nth term (grows as O(lambda^n), lambda ≈ 1.3036).
    # Space Complexity: O(L) auxiliary space; iterative approach avoids recursion stack overhead.
    def countAndSay(self, n: int) -> str:
        current = "1"

        for _ in range(n - 1):
            nextParts: list[str] = []
            count = 1

            for i in range(1, len(current)):
                if current[i] == current[i - 1]:
                    count += 1
                else:
                    nextParts.append(f"{count}{current[i - 1]}")
                    count = 1

            nextParts.append(f"{count}{current[-1]}")
            current = "".join(nextParts)

        return current
