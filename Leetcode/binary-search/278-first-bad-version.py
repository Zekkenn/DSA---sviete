# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

import math

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 0
        hi = n
        while low < hi:
            mid = math.floor( low - (low - hi) / 2 )
            if isBadVersion(mid):
                hi = mid
            else:
                low = mid + 1
        return low
