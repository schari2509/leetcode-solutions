class Solution:

    # Time Complexity: O(n) where n = len(nums); single pass with O(1) average hash map operations.
    # Space Complexity: O(min(n, k)) to store prefix sum remainder frequencies in prefixCounts.
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        prefixCounts = {0: 1}
        currentSum = 0
        total = 0

        for num in nums:
            currentSum += num
            remainder = currentSum % k
            count = prefixCounts.get(remainder, 0)
            total += count
            prefixCounts[remainder] = count + 1

        return total
