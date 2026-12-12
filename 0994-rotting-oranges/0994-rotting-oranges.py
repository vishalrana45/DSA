class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        
        def valid(i, j, n, m):
            if i < 0 or i >= n or j < 0 or j >= m:
                return False
            return True
        
        min = 0
        fresh = 0
        q = deque()

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    fresh += 1

        def bfs():
            nonlocal min, fresh

            while q and fresh > 0:
                for _ in range(len(q)):
                    i, j = q.popleft()

                    directions = [
                        (i+1, j),
                        (i-1, j),
                        (i, j+1),
                        (i, j-1)
                    ]
                
                    for x, y in directions:
                        if valid(x, y, n, m) and grid[x][y] == 1:
                            grid[x][y] = 2
                            fresh -= 1
                            q.append((x, y))
                    
                min += 1
            
        bfs()

        if fresh > 0:
            return -1
        
        return min