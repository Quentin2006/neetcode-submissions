class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        l, r = 0, len(heights)-1

        while l < r:
            cur_area = min(heights[l], heights[r]) * (r-l)
            max_area = max(max_area, cur_area)

            if heights[l+1] < heights[r-1]:
                r -= 1
            else:
                l += 1

        return max_area