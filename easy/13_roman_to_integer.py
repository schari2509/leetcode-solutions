class Solution:

    # Time Complexity: O(n) where n = len(s) (O(1) bounded since n <= 15).
    # Space Complexity: O(1) for the fixed 7-symbol Roman numeral map.
    def romanToInt(self, s: str) -> int:
        alphabet = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000,
        }

        prevVal = 0
        ans = 0

        for char in s:
            currVal = alphabet[char]
            if prevVal and prevVal < currVal:
                # Undo the previous addition and add (currVal - prevVal).
                ans += currVal - 2 * prevVal
            else:
                ans += currVal
            prevVal = currVal

        return ans
