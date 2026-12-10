class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        w = 1
        res = 0

        # for each num go through once with w = 1, then agina with w =2, untill w == len(nums)

        while w <= len(nums):
            for i in range(len(nums)-w+1):
                if sum(nums[i:i+w]) == k:
                    res += 1
            w+=1

        return res


