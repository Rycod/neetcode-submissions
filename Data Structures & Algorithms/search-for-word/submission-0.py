class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path = set()
        ROWS, COLS = len(board), len(board[0])
        BMAP, WMAP = defaultdict(int), defaultdict(int)
        for i in range(ROWS):
            for j in range(COLS):
                BMAP[board[i][j]] += 1
        for ch in word:
            WMAP[ch] += 1
            if ch not in BMAP or WMAP[ch] > BMAP[ch]:
                return False
        def valid(r,c,i):
            # print(i)
            return min(r,c) >= 0 and r < ROWS and c < COLS and (r,c) not in path and board[r][c] == word[i]
        def dfs(r,c,i):
            path.add((r,c))
            # print(path)
            if i == len(word)-1:
                return True
            found = False
            if valid(r+1,c,i+1):
                found |= dfs(r+1,c,i+1)
                if found: return True
            if valid(r,c+1,i+1):
                found |= dfs(r,c+1,i+1)
                if found: return True
            if valid(r-1,c,i+1):
                found |= dfs(r-1,c,i+1)
                if found: return True
            if valid(r,c-1,i+1):
                found |= dfs(r,c-1,i+1)
                if found: return True
            path.remove((r,c))
            return found
        for i in range(ROWS):
            for j in range(COLS):
                if not valid(i,j,0):
                    continue 
                if dfs(i,j,0):
                    return True
        return False


            