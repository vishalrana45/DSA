class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        #build adjacency list
        adj = [[] for _ in range(n + 1)]

        for u, v, w in times:
            adj[u].append((v, w))

        time = [float('inf')] * (n + 1) #nodes numbered from 1 to n
        time[k] = 0
        
        min_heap = []
        heapq.heappush(min_heap, (0, k))
        
        while min_heap:
            t, node = heapq.heappop(min_heap)
            
            if t > time[node]:
                continue
            
            for nei, weight in adj[node]:
                new_time = t + weight
                
                if new_time < time[nei]:
                    time[nei] = new_time
                    heapq.heappush(min_heap, (new_time, nei))
        
        #check if all nodes are reachable
        max_time = max(time[1:])

        return max_time if max_time != float('inf') else -1