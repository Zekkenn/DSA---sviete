# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

import math

class Solution:
    def guessNumber(self, n: int) -> int:
        low = 1
        hi = n + 1
        while low < hi:
            mid = math.floor( low - (low - hi) / 2 )
            found = guess(mid)
            if found < 0:
                # Higher
                hi = mid
            elif found > 0:
                # Lower
                low = mid + 1
            else:
                return mid
