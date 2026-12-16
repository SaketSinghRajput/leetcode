class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)

        num = 0
        MAX = 2**31 - 1 if sign == 1 else 2**31

        while x:
            di = x % 10

            if num > (MAX - di) // 10:
                return 0

            num = num * 10 + di
            x = x // 10

        return sign * num