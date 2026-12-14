class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        unique = sum(set(nums))
        return [sum(nums) - unique, n*(n+1)//2 - unique]