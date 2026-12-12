class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        LEN = len(s)
        if LEN <= 1:
            return LEN
        seen = set()
        l = 0
        mx = 0
        for r in range(LEN):
            while s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            mx = max(mx, r-l+1)
        return mx