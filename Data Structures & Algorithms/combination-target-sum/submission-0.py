class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        '''
        Steps of backtracking:
        1. Base Case
        2. Try and Exclude
        3. Choose
        4. Explore
        5. Undo
        '''
        res = []
        candidates.sort()
        def dfs(i, path, csum):
            #1. Base
            if csum == target:
                res.append(path.copy())
                return
            #2. Try and Exclude
            if i == len(candidates) or csum + candidates[i]> target:
                return
            #3. Choose (with Repeats)
            path.append(candidates[i])
            #4.Explore
            dfs(i, path, csum+candidates[i])
            #5. Undo
            path.pop()
            dfs(i+1, path, csum)
        dfs(0, [], 0)
        return (res)