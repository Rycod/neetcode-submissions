class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        unresolved = []
        res = [0]*len(temperatures)
        for i, temp in enumerate(temperatures):
            while unresolved and temp > unresolved[-1][0]:
                res[(unresolved[-1][1])] = i - (unresolved[-1][1])
                unresolved.pop()
            unresolved.append((temp,i))
        # print(res)
        return res