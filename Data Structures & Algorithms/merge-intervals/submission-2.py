class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        we have sorted list of intervals, sorted asc by first element

        intervals = [[1,3],[1,5],[6,7]]

        we can just compare if intervals[i][1] > intervals[i+1][0], then we can merge the interval
        """

        intervals.sort()

        res = []
        i = 0
        while i < len(intervals):
            if i+1 < len(intervals) and intervals[i][1] >= intervals[i+1][0]:
                res.append([intervals[i][0], max(intervals[i+1][1], intervals[i][1])])
                i += 1
            else:
                res.append(intervals[i])
            i+=1

        return res

