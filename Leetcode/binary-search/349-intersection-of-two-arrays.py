class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        initial_data = set(nums1)
        intersection = set()
        for value in nums2:
            if value in initial_data:
                intersection.add(value)
        return list(intersection)
