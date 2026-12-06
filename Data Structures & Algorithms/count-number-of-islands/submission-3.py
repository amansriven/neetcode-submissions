class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            if grid[r][c] == '1':
                grid[r][c] = '0'
            else: return

            if r < len(grid) - 1:
                dfs(r+1, c)
            if r > 0:
                dfs(r-1, c)
            if c < len(grid[0]) - 1:
                dfs(r, c+1)
            if c > 0:
                dfs(r, c-1)
        
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    dfs(i, j)
                    islands += 1

        return islands