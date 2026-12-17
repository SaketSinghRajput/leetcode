class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ele = 0
        for i in range(len(nums)):
            ele ^= nums[i]
        
        return ele
        