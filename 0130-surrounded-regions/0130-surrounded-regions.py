class Solution:
    def solve(self, board: list[list[str]]) -> None:
        n = len(board)
        m = len(board[0])
        
        def valid(i, j, n, m):
            if i < 0 or i >= n or j < 0 or j >= m:
                return False
            return True
        
        def dfs(i, j):
            if not valid(i, j, n, m) or board[i][j] != "O":
                return

            board[i][j] = "#"  # mark as visited

            dfs(i+1, j)  # down
            dfs(i-1, j)  # up
            dfs(i, j+1)  # right
            dfs(i, j-1)  # left
        
        # Check first and last columns
        for i in range(n):
            dfs(i, 0)
            dfs(i, m - 1)

        # Check first and last rows
        for j in range(m):
            dfs(0, j)
            dfs(n - 1, j)

        for i in range(n):
            for j in range(m):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "#":
                    board[i][j] = "O" 