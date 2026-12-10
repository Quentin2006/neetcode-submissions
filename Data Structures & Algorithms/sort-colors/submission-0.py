class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l, r = 0, 1

        while l < r and r < len(nums):
            if nums[r] < nums[l]:
                hold = nums[l]
                nums[l] = nums[r]
                nums[r] = nums[l]
                l+=1
            r+=1
        