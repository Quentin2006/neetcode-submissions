class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # brute force
        # start at ith index, and go till n
        # if any part of that sum == k, increment subarraySums
        # go untill i == k
        subarraySums = 0
        for i in range(len(nums)):
            sum = 0
            for j in range(i, len(nums)):
                sum += nums[j]
                if sum == k:
                    subarraySums += 1
                
        return subarraySums
                
