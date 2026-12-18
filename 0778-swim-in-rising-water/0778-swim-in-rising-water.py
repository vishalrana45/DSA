class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        dist = [[float('inf')] * col for _ in range(row)]

        dist[0][0] = grid[0][0]

        min_heap = []
        heapq.heappush(min_heap, (grid[0][0], 0, 0))

        while min_heap:
            d, r, c  = heapq.heappop(min_heap)

            # Skip if we already found a better path
            if d > dist[r][c]:
                continue

            # Check if we reached the destination
            if r == row - 1 and c == col - 1:
                return d
            
            # Explore all four directions
            for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:

                # Calculate neighboring cell coordinates
                nr = r + dr
                nc = c + dc

                # Check if neighbor is inside the matrix
                if 0 <= nr < row and 0 <= nc < col:
                    ans = max(d, grid[nr][nc])

                    if ans < dist[nr][nc]:
                        dist[nr][nc] = ans
                        heapq.heappush(min_heap, (ans, nr, nc))

        return -1