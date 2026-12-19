class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ADJ = [(1,0),(-1,0),(0,1),(0,-1)]
        R,C = len(grid), len(grid[0])
        count = 0
        def dfs(x,y):
            grid[x][y] = '0'
            for dx, dy in ADJ:
                nx,ny = x+dx, y+dy
                if 0 <= nx < R and 0 <= ny < C and grid[nx][ny] == '1':
                    dfs(nx,ny)
        for x in range(R):
            for y in range(C):
                if grid[x][y] == '1':
                    count += 1
                    dfs(x,y)
        return count