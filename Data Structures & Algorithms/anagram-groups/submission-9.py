class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(list)
        for wrd in (strs):
            f = [0]*26
            for c in wrd:
                f[ord(c) - ord('a')] += 1
            ft = tuple(f)
            mp[ft].append(wrd)
        return list(mp.values())