class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        data = {}
        for i in range(len(nums)):
            data[ nums[i] ] = i

        for a, b in operations:
            nums[ data[a] ] = b
            data[b] = data[a]
            del data[a]

        return nums
