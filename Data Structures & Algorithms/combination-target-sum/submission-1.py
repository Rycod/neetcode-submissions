class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        path = []
        def bt(i):
            if sum(path) == target:
                res.append(path[:])
                return
            if sum(path) > target:
                return
            for j in range(i, len(nums)):
                if sum(path) + nums[j] > target:
                    return
                path.append(nums[j])
                bt(j)
                path.pop()
        bt(0)
        return res