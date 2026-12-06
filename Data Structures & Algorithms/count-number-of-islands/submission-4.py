class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        rows, cols = len(grid), len(grid[0])

        def bfs(row, col):
            q = deque([(row, col)])
            grid[row][col] = '0'

            while q:
                r, c = q.popleft()
                for x, y in ([(1, 0), (-1, 0), (0, 1), (0, -1)]):
                    dr, dc = r + x, c + y
                    if 0 <= dr <= rows - 1 and 0 <= dc <= cols - 1 and grid[dr][dc] == '1':
                        q.append((dr, dc))
                        grid[dr][dc] = '0'
        
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    bfs(i, j)
                    islands += 1

        return islands