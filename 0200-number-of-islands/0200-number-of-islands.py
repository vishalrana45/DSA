class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        
        def valid(i, j, n, m):
            if i < 0 or i >= n or j < 0 or j >= m:
                return False
            return True
        
        def dfs(i, j):
            if not valid(i, j, n, m) or grid[i][j] == "0":
                return

            grid[i][j] = "0"  # mark as visited

            dfs(i+1, j)  # down
            dfs(i-1, j)  # up
            dfs(i, j+1)  # right
            dfs(i, j-1)  # left
        
        count = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)

        return count