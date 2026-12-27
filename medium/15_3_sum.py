class Solution:

    # Time Complexity: O(n^2) where n = len(nums); O(n log n) sort plus O(n^2) two-pointer scan.
    # Space Complexity: O(n) for the sorted copy and sorting overhead (excluding the output list).
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums = sorted(nums)
        triplets = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    triplets.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return triplets
