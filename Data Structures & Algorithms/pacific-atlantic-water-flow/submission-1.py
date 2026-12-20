class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        ro,co = len(heights), len(heights[0])
        pac, atl = set(), set()
        adj = [(1,0), (0,1), (-1,0), (0,-1)]
        def dfs(x,y,seen):
            seen.add((x,y))
            for dx,dy in adj:
                nx, ny = x+dx, y+dy
                if (0<=nx<ro and 0<=ny<co and (nx,ny) not in seen and heights[nx][ny]>=heights[x][y]):
                    dfs(nx,ny,seen)
        for i in range(ro):
            dfs(i,0,pac)
            dfs(i,co-1,atl)
        for i in range(co):
            dfs(0,i,pac)
            dfs(ro-1,i,atl)
        res = []
        for i in range(ro):
            for j in range(co):
                if (i,j) in pac and (i,j) in atl:
                    res.append([i,j])
        return res