class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        i = 0
        k = 0
        count = [0]

        while i < len(nums):
            if nums[i] == 1:
                count[k] += 1
            else:
                count.append(0)
                k += 1

            i += 1

        return max(count)