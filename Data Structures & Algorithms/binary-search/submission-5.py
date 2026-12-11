class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.bs(nums, target, 0, len(nums) -1 )
        
    def bs(self, nums: List[int], target: int, l: int, r: int) -> int:

        mid = (l+r)//2
        if nums[mid] == target:
            return mid
            
        if l == r:
            return -1

        # if less, go left
        if target < nums[mid]:
            return self.bs(nums, target, l, mid-1)
        return self.bs(nums, target, mid+1, r)
