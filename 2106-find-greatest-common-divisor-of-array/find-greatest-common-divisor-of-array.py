import math
class Solution:
    def findGCD(self, nums: list[int]) -> int:
        nums.sort()
        sn = nums[0]
        ln = nums[len(nums)-1]
        return math.gcd(sn, ln)
