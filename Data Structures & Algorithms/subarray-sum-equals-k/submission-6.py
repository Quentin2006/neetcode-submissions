class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        w = 1
        res = 0

        # for each num go through once with w = 1, then agina with w =2, untill w == len(nums)

        while w <= len(nums):
            cur_sum = sum(nums[0:w])

            for i in range(1, len(nums)-w+1):
                if cur_sum == k:
                    res += 1

                cur_sum -= nums[i-1]
                cur_sum += nums[i+w-1]


            if cur_sum == k:
                res += 1

            w+=1

        return res


