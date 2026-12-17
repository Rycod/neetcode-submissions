class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        res.append([])
        def dfs(path, i):
            # print(path)
            #Base
            if len(path) == len(nums):
                res.append(path[:])
                return
            #Choose
            path.append(nums[i])
            res.append(path[:])
            for j in range(i+1, len(nums)):
                dfs(path, j)
            #Unchoose
            path.pop()
        for i in range(len(nums)):
            dfs([], i)
        return res