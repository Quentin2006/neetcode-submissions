class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        """
        # Time: O(n)
        # Space: O(m), where m = count of uniuqe nums in nums

        freq_nums = Counter(nums)
        maxNum = 0
        maxFreq = 0
        for num, freq in freq_nums.items():
            if freq > maxFreq:
                maxNum = num
                maxFreq = freq
    
        return maxNum
        """

        count = 0
        curNum = nums[0]

        for num in nums:
            if curNum == num:
                count += 1
            else:
                count -= 1

            if count == 0:
                curNum = num


        return curNum