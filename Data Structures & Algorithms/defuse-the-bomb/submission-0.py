class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        res = [0]*len(code)
        if k == 0:
            return res
        if k > 0:
            for i in range(len(code)):
                for j in range(i, i+k):
                    res[i] += code[(j+1)%len(code)]
            return res
        for i in range(len(code)):
            for j in range(i+k, i):
                # print(i,j, j%len(code))
                res[i] += code[(j)%len(code)]
        return res
