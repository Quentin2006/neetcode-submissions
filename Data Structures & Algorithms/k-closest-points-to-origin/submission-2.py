class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        """
        have minheap holding (distance, (x, y))
        """

        mh = [[x**2 + y**2, (x,y)] for x, y in points]

        heapq.heapify(mh)

        res = []

        for _ in range(k):
            _, (x,y) = heapq.heappop(mh)
            res.append([x,y])
            

        return res