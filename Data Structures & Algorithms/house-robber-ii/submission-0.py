class Solution:
    def rob(self, nums: List[int]) -> int:

        def dfs(i: int)->int:
            # rob this house and skip
            return max(nums[i] + dfs(i + 2), dfs(i + 1))
        
        return dfs(0)