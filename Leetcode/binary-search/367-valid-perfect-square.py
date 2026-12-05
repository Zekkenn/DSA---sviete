import math


class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if (num == 1):
            return True
        low = 1
        hi = num // 2 + 1
        while low < hi:
            mid = math.floor(low - (low - hi) / 2)
            candidate = mid * mid
            if candidate == num:
                return True

            if candidate < num:
                low = mid + 1
            else:
                hi = mid
        return False
