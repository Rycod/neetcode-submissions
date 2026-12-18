class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ADJ = [
            (0,1),(1,0),
            (0,-1), (-1,0)
        ]
        ROWS, COLS = len(image), len(image[0])
        bc = image[sr][sc]
        seen = set()
        def dfs(x,y):
            image[x][y] = color
            for dx,dy in ADJ:
                nx, ny = x+dx, y+dy
                if 0 <= nx < ROWS and 0 <= ny < COLS and image[nx][ny] == bc and (nx,ny) not in seen:
                    seen.add((nx,ny))
                    dfs(nx,ny)
        dfs(sr,sc)
        return image