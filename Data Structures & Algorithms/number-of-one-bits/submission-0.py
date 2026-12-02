class Solution:
    def hammingWeight(self, n: int) -> int:
        if n == 0:
            return 0
        res = 0
        while n > 0:
            res += n%2
            n = int(n/2)
        return res

