class Solution:

    # Time Complexity: O(n^2) where n = len(nums); O(n log n) sort plus O(n^2) two-pointer scan.
    # Space Complexity: O(n) for the sorted copy and sorting overhead.
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums = sorted(nums)
        minDiff = float('inf')
        solution = 0

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                diff = abs(target - total)
                if diff < minDiff:
                    solution = total
                    minDiff = diff

                if total > target:
                    right -= 1
                elif total < target:
                    left += 1
                else:
                    return solution

        return solution
