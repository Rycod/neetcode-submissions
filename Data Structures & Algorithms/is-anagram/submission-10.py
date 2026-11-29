class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freqs = defaultdict(int)
        freqt = defaultdict(int)
        for ch in s:
            freqs[ch] += 1
        for ch in t:
            freqt[ch] += 1
        return freqs == freqt