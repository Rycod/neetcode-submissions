class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        count = 0
        def ispreandsuff(s1, s2):
            print(s1, s2[:len(s1)], s2[len(s2)-len(s1)+2:])
            return s1 == s2[:len(s1)] and s1 == s2[len(s2)-len(s1):] or s1 == s2
        # print(ispreandsuff('aba', 'ababa'))
        count = 0
        for i in range(len(words)-1):
            for j in range(i+1, len(words)):
                if ispreandsuff(words[i], words[j]):
                    count += 1
        return count