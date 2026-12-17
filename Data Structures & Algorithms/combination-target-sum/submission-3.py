class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        path = []
        sump = [0]
        def bt(i):
            if sump[0] == target:
                res.append(path[:])
                return
            if sump[0] > target:
                return
            for j in range(i, len(nums)):
                if sump[0] + nums[j] > target:
                    return
                path.append(nums[j])
                sump[0] += nums[j]
                bt(j)
                sump[0] -= path.pop()
                
        bt(0)
        return res