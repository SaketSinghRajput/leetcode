class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        i = 0
        while i < len(nums):
            for j in range(i+1, len(nums)):
                if (nums[i] + nums[j] == target) and i != j:
                    return i,j
            i += 1 

        