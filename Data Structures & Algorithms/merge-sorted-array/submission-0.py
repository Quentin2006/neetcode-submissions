
class Solution:


    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        # iterate though all nums in nums2
        # if nums2[i] < nums1[i], add nums2[i] in nums1[i], moving all nums1[i] forward

        # curIndex is index in nums1, numToInsert is the number we want to "push" into nums1
        def moveInsert(curIndex, numToInsert):
            nums1.insert(curIndex, numToInsert)
            nums1.pop()

        for i in range(n):
            if nums2[i] < nums1[i] or m == 0:
                print("adding")
                moveInsert(i, nums2[i])