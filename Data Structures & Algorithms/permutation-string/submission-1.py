class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #Create all permutations of s1
        #Check s1 perm in s2, return True if yes for any
        #>abc<|>dcd<a d>cda<
        #use counter instead
        s1freq = defaultdict(int) #what to match against
        s2freq = defaultdict(int) #window
        if len(s1) > len(s2):
            return False
        k = len(s1)
        for i, ch in enumerate(s1):
            s1freq[ch] += 1
            s2freq[s2[i]] += 1

        for r in range(k, len(s2)):
            if s1freq == s2freq: return True
            s2freq[s2[r]] += 1
            s2freq[s2[r-k]] -=1
            if s2freq[s2[r-k]] == 0: del s2freq[s2[r-k]]

        return s2freq == s1freq