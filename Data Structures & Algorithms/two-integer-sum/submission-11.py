class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        """
        # time:  O(n^2)
        # space: O(1)
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i < j and nums[i] + nums[j] == target:
                    return [i, j]
        """

        # we can take advantage of the fact the list is sorted
        l, r = 0, len(nums)-1

        while r > l:
            want =  target - nums[l]
            if (want < nums[r]):
                r -= 1
            elif want > nums[r]:
                l += 1 
            else:
                return [l, r]

