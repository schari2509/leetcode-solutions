class Solution:

    # Time Complexity: O(m * n) where m = len(num1) and n = len(num2).
    # Space Complexity: O(m + n) to store the intermediate digit array and output string.
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        digits = [0] * (m + n)
        zeroOrd = ord("0")

        for i in range(m - 1, -1, -1):
            d1 = ord(num1[i]) - zeroOrd
            for j in range(n - 1, -1, -1):
                product = d1 * (ord(num2[j]) - zeroOrd)
                total = product + digits[i + j + 1]
                digits[i + j + 1] = total % 10
                digits[i + j] += total // 10

        startIndex = 0
        while startIndex < len(digits) and digits[startIndex] == 0:
            startIndex += 1

        return "".join(chr(dig + zeroOrd) for dig in digits[startIndex:])
