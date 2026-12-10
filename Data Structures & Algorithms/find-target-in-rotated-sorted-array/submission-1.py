class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        nums is a "sorted" array that has be rotated up to n times

        so nums can equal the following:

        [3,4,5,6,1,2], [1,2,3,4,5,6], or any roation of the such

        we want to fix the index of target in this rotated array nums

        must be time O(lg(n))

        we must ues some form of binary search

        in my head this is a 2 pass approach, where we first find where the min value in nums is,
        this will be our start for bin search, this will run in lgn time

        we can then perform binary search knowing the start of the array
        """

        startIdx = self.minBinSearch(nums, 0, len(nums)-1)

        return self.offsetBinSearch(nums, target, 0, len(nums)-1, startIdx)

    def offsetBinSearch(self, nums: List[int], target: int, l: int, r: int, roation: int) -> int:
        """
        1,2,3,4,5,6
        l   i     r

        i = 5-0-0//2 = 3
        
        roation = 4, l = 4, r = 3
        3,4,5,6,1,2
        r       l i

        i = 0 - 4 - 4 //2 +1= -5
        """
        mid = (l + r) // 2
        i = (mid + roation) % len(nums)

        if l > r: return -1
        if nums[i] == target:
            return i
        
        # go left
        if nums[i]>target:
            return self.offsetBinSearch(nums, target, l, mid-1, roation)
        # go right
        return self.offsetBinSearch(nums, target, mid+1, r, roation)


        

    def minBinSearch(self, nums: List[int], l: int, r: int) -> int:
        """
        3,4,5,6,1,2
        l   i     r

        is l < r, no so we must go right

        3,4,5,6,1,2
            l i   r

        is l < r, no so we must go right

        3,4,5,6,1,2
              l i r

        if l < r, no so we myust go right
        3,4,5,6,1,2
                l r

        now r-l == 1, we return the idx of min(l, r)

        [1,2,3,4,5,6]
         l   i     r

        [1,2,3,4,5,6]
         l   r

        [1,2,3,4,5,6]
         l  r
        """


        if r-l == 1:
            return l if nums[l] < nums[r] else r
        if l == r:
            return l

        if nums[l] < nums[r]:
            return self.minBinSearch(nums, l, (r-l)//2 + l)

        return self.minBinSearch(nums, (r-l)//2 + l, r)