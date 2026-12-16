class Solution:
    def countDigits(self, num: int) -> int:
        count = 0
        a = num
        while a:
            di = a % 10
            if num % di == 0:
                count += 1
            a = a //10
        return count
        