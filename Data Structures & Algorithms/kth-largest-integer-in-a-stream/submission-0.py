class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        self.sk = k 
        heapq.heapify(self.nums)

    def add(self, val: int) -> int:
        # print(self.nums)
        heapq.heappush(self.nums, val)
        return heapq.nlargest(self.sk, self.nums)[-1]