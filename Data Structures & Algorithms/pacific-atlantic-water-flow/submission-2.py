class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        ro,co = len(heights), len(heights[0])
        adj = [(1,0), (0,1), (-1,0), (0,-1)]
        pac, atl = set(), set()
        res = []
        def dfs(x,y,seen):
            seen.add((x,y))
            for dx,dy in adj:
                nx, ny = x+dx, y+dy
                if (0<=nx<ro and 0<=ny<co and (nx,ny) not in seen and heights[nx][ny]>=heights[x][y]):
                    dfs(nx,ny,seen)
        for i in range(ro):
            dfs(i,0,pac)
            dfs(i,co-1,atl)
        for j in range(co):
            dfs(0,j,pac)
            dfs(ro-1,j,atl)
        for x in range(ro):
            for y in range(co):
                if (x,y) in pac and (x,y) in atl:
                    res.append([x,y])
        return res