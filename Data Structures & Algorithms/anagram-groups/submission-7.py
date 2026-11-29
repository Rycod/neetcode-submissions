class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = {}
        for wrd in (strs):
            f = [0]*26
            for c in wrd:
                f[ord(c) - ord('a')] += 1
            ft = tuple(f)
            if ft in mp:
                mp[ft].append(wrd)
            else:
                mp[ft] = [wrd]
        res = []
        for val in mp.values():
            res.append(val)
        return res