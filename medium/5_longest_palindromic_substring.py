class Solution:

    # Time Complexity: O(n^2) where n = len(s); expanding from 2n - 1 centers takes O(n) each in the worst case.
    # Space Complexity: O(1) auxiliary space (excluding the returned substring slice).
    def longestPalindrome(self, s: str) -> str:
        if len(s) <= 1:
            return s

        bestStart, maxLen = 0, 1

        def expandFromCenter(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1

            return left + 1, right - left - 1

        for i in range(len(s) - 1):
            for left, right in ((i, i), (i, i + 1)):
                start, length = expandFromCenter(left, right)
                if length > maxLen:
                    bestStart = start
                    maxLen = length

        return s[bestStart : bestStart + maxLen]
