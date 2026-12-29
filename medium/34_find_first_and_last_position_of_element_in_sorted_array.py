class Solution:

    # Time Complexity: O(log n) where n = len(nums); two binary searches.
    # Space Complexity: O(1) auxiliary space.
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def findBound(isFirst: bool) -> int:
            left, right = 0, len(nums) - 1
            bound = -1

            while left <= right:
                mid = left + (right - left) // 2
                if nums[mid] == target:
                    bound = mid
                    if isFirst:
                        right = mid - 1
                    else:
                        left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return bound

        firstIndex = findBound(True)
        if firstIndex == -1:
            return [-1, -1]

        lastIndex = findBound(False)
        return [firstIndex, lastIndex]
