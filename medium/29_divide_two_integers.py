class Solution:

    # Time Complexity: O(1) — fixed 32-bit scan (O(log(|dividend|)) bit shifts).
    # Space Complexity: O(1) auxiliary space.
    def divide(self, dividend: int, divisor: int) -> int:
        intMin = -(1 << 31)
        intMax = (1 << 31) - 1

        # Only possible 32-bit signed overflow case: -2^31 / -1 = 2^31
        if dividend == intMin and divisor == -1:
            return intMax

        isNegative = (dividend < 0) ^ (divisor < 0)
        absDividend = abs(dividend)
        absDivisor = abs(divisor)

        quotient = 0
        for shift in range(31, -1, -1):
            if (absDividend >> shift) >= absDivisor:
                quotient += 1 << shift
                absDividend -= absDivisor << shift

        return -quotient if isNegative else quotient
