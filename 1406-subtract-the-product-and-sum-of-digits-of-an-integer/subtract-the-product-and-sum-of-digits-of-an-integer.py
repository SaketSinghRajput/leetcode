class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        summ = 0
        mul = 1
        while n:
            di = n %10
            summ = summ + di
            mul = mul * di
            n = n // 10
        return(mul - summ)
        