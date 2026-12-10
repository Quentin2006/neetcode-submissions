class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        # have 2 pointers,
        # l = current num we are looking at
        # r = num we can swap if nums[l] == val
        l, r = 0, len(nums)-1
        if (r == 0):
            return 0

        while (l < r):
            if (nums[l] == val):
                # set r pointer to ensure its not val
                while (l < r and nums[r]==val):
                    r -= 1
                # perform swap
                print(nums, nums[r], nums[l], r, l)
                nums[l], nums[r] = nums[r], nums[l]
                print(nums)
            l += 1

        return r
