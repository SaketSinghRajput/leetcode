class Solution:
    def isHappy(self, n: int) -> bool:
        while n != 1 and n != 4:
            total = 0
            while n:
                n, d = divmod(n, 10)
                total += d * d
            n = total
        return n == 1