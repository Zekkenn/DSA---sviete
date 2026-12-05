import math
class Solution:
    def arrangeCoins(self, n: int) -> int:
        a = 1
        b = 1
        c = -2 * n
        solution = (- b + math.sqrt( b**2 - 4*a*c)) / (2*a)
        return math.floor(solution)
