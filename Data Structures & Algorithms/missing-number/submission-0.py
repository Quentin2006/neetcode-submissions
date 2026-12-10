class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        targetSum = (n * (n+1))/2

        realSum = sum(nums)

        return int(targetSum - realSum)