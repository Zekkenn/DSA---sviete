class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        low = 0
        hi = len(arr)
        while low < hi:
            mid = math.floor(low - (low - hi) / 2)
            # arr[mid] - mid - 1 tells how many numbers are missing for that position
            distance = arr[mid] - mid - 1
            if distance >= k:
                hi = mid
            else:
                low = mid + 1

        if (low == len(arr)):
            return arr[low - 1] + k - (arr[low - 1] - low)

        return arr[low] - ((arr[low] - low) - k)
