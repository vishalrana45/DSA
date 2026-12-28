class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        dp = {}
        m = len(grid)
        n = len(grid[0])

        def fun(i, j):
            if i >= m or j >= n:
                return float('inf')
            
            if i == m-1 and j == n-1:
                return grid[i][j]

            if (i, j) in dp:
                return dp[(i, j)]
            
            dp[(i, j)] = grid[i][j] + min(fun(i+1, j), fun(i, j+1))
            return dp[(i, j)]

        return fun(0, 0)