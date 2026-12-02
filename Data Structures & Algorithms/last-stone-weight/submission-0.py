class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] *= -1
        heapq.heapify(stones)
        while len(stones) > 1:
            hv, hv2 = heapq.heappop(stones), heapq.heappop(stones)
            if hv < hv2:
                heapq.heappush(stones, hv-hv2) #-6 - -4
        if stones:
            return -stones[0]
        return 0  