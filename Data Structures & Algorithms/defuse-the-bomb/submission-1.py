class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        ln = len(code)
        res = [0]*ln
        if k == 0:
            return res
        if k > 0:
            for i in range(ln):
                for j in range(i, i+k):
                    res[i] += code[(j+1)%ln]
            return res
        for i in range(ln):
            for j in range(i+k, i):
                # print(i,j, j%len(code))
                res[i] += code[(j)%ln]
        return res
