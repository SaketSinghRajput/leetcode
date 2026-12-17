class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        l = len(nums)
        if k > l:
            k = k%l
        nums.reverse()
        nums[0:k] = nums[0:k][::-1]
        nums[k:l] = nums[k:l][::-1]