class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = Counter(nums)

        num, count = 0,0

        for key, val in freq:
            if count < val:
                num = key
                count = val

        return num