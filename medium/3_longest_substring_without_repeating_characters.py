class Solution:

    # Time Complexity: O(n) where n = len(s); each character is added and removed at most once.
    # Space Complexity: O(min(n, m)) where m is the character set size, to store windowChars.
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        windowChars = set()
        maxLen = 0

        while right < len(s):
            while s[right] in windowChars:
                windowChars.remove(s[left])
                left += 1

            windowChars.add(s[right])
            maxLen = max(maxLen, right - left + 1)
            right += 1

        return maxLen
