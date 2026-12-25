class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        if len(fruits) == 1:
            return 1
        l, r = 0, 1
        t1, t2, t1i, t2i = fruits[l], fruits[r], 0, 1
        mx = float('-inf')
        while r < len(fruits):
            if fruits[r] != t1 and fruits[r] != t2:
                if t1i < t2i:
                    l = t1i + 1
                    t1 = fruits[r]
                else:
                    l = t2i+1
                    t2 = fruits[r]
            if fruits[r] == t1:
                t1i = r
            if fruits[r] == t2:
                t2i = r
            
            mx1 = max(mx, r-l+1)
            if mx1 > mx:
                mx = mx1
                # print(l,r)
            r += 1

        return mx