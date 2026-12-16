class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        i = 0
        if n == 0 or n < 0:
            return False
        while 3**i <= n:
            if 3**i == n:
                return True
            i += 1
        return False


        