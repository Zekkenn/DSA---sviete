import math


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        hi = len(nums)
        while low < hi:
            mid = math.floor(low - (low - hi) / 2)
            if nums[mid] == target:
                return mid

            if nums[mid] < target:
                low = mid + 1
            else:
                hi = mid
        return low
