class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """
        we have an unsorted int list nums, and an int k

        we want to find all subarrays whos sum == k

        we can keep track of a running total r, and a lookup map m

        we can init the map to {0:1} indicating that if we have 
        we need a 0, we have one of thoes in the array (that being the empty array)

        nums = [2,-1,1,2], k = 2
                i
        want = k - nums[i] = 2 - 2 = 0

        do we have 0 in the map? yes -> r += m[want]
        m[curSum] +=1

        nums = [2,-1,1,2], k = 2
                   i
        curSum = 2 + -1 = 1
        want = k - nums[i] = 2 - 1 = 1

        do we have 0 in the map? NO 
        m[cursum] +=1

        .
        .
        .
        """

        prefixLookup = {0:1}
        curSum = 0
        res = 0

        for i in range(len(nums)):
            curSum += nums[i]
            want = k - curSum
            
            res += prefixLookup.get(nums[i], 0)

            if prefixLookup.get(curSum, -1) != -1:
                prefixLookup[curSum] += 1
            else:
                prefixLookup[curSum] = 1


        return res + 1


