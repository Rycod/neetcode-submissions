class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        #Base
        #Choose
        #Unchoose
        path = []
        res = []
        def bt(i):
            res.append(path[:])
            for j in range(i, len(nums)):
                path.append(nums[j])
                bt(j+1)
                path.pop()
        bt(0)
        return res