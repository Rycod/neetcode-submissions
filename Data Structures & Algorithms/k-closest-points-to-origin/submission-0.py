class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pheap = []
        for x, y in points:
            heapq.heappush(pheap, [(x**2+y**2)**0.5, x, y])
        res = []
        for d,x,y in heapq.nsmallest(k, pheap):
            res.append([x,y])
        return res