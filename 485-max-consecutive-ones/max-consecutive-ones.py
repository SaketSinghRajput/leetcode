class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = maxm = 0

        for num in nums:
            if num == 1:
                count += 1
                maxm = max(maxm, count)
            else:
                count = 0

        return maxm