class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        ans = []
        os = s.count('1')
        if (os) > 0:
            ans = ['1']*(os-1)
            ans.extend(['0']*(len(s)-os))
        ans.append('1')
        print(ans)
        return ''.join(ans)