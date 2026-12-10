class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """DefaultDict, 
        [2,-1,1,2], k=2

        keep track of current running sum, and sums of each idx

        foundSums = {0}
        curSum = 0
        res = 0

        ITER 1
        num = 2

        curSum = 0 + 2
        want = 2 - 2

        0 is in foundSums, so

        res = 0 + 1
        foundSums = {0, 2}



        ITER 2

        curSum = 0 + 2 + -1 = 1
        want = 2 - 1

        1 is not in foundSums, so

        res = 0 + 1
        foundSums = {0, 2, 1}


        ITER 3

        curSum = 0 + 2 + -1 + 1 = 0
        want = 2

        2 is in foundSums, so

        res = 0 + 1 + 1
        foundSums = {0, 2, 1}

        
        ITER 4

        curSum = 0 + 2 + -1 + 1 + 2= 2
        want = 2 - 2 = 0

        0 is in foundSums, so

        res = 0 + 1 + 1 + 1
        foundSums = {0, 2, 1}


        """

        foundSums = {0:1}
        curSum = 0
        res = 0

        for num in nums:

            curSum += num
            want = curSum - k

            if want in foundSums.keys():
                res += foundSums.get(want, 0)
            
            if foundSums.get(curSum, -1) != -1:
                foundSums[curSum] += 1
            else:
                foundSums[curSum] = 1


        return res
        
