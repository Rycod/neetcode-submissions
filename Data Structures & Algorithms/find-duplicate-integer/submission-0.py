class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hm = defaultdict(int)
        for n in nums:
            hm[n] += 1
            if hm[n] > 1:
                return n
        return -1