class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        we have a list of intervals [[1,3],[1,5],[6,7]]

        we want to merge the intervals st we return [[1,5],[6,7]]


        [[1,3],[1,5],[6,7]]
           l     r

        we can look if l[0] == r[0], them l[1] = r[1], del r

        [[1,5],[6,7]]
           l     r




        [[1,3]]
           l     r

        if l[0] == r[0], them l[1] = r[1], del r, NO
        if l[1] == r[0], them l[1] = r[1], del r



        [[1,4],[0,4]]
           l     r

        if intervals[l][0] < intervals[r][0]:
            intervals[l][0] = intervals[r][0]
            intervals[l][1] = max(intervals[l][1], intervals[r][1])

        """

        intervals.sort()

        l, r = 0, 1

        while r < len(intervals):
            if intervals[l][0] == intervals[r][0]:
                intervals[l][1] = max(intervals[r][1], intervals[l][1])
                del intervals[r]
            elif intervals[l][1] >= intervals[r][0]:
                intervals[l][1] = max(intervals[r][1], intervals[l][1])
                del intervals[r]
            else:
                l+=1
                r+=1
            

        return intervals




