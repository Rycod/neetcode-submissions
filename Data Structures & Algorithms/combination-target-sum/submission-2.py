class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        path = []
        sump = 0
        def bt(i):
            nonlocal sump
            if sump == target:
                res.append(path[:])
                return
            if sump > target:
                return
            for j in range(i, len(nums)):
                if sump + nums[j] > target:
                    return
                path.append(nums[j])
                sump += nums[j]
                bt(j)
                sump -= path.pop()
                
        bt(0)
        return res