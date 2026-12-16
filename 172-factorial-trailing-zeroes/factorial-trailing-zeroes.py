import math
class Solution:
    def trailingZeroes(self, n: int) -> int:
        if n == 0:
            return 0
        result = math.factorial(n)
        
        i = 0
        count = 0
        while result % 10 == 0:
            count += 1
            result //= 10

        return count


        