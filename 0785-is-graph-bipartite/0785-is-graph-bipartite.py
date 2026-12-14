class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        color = [0] * len(graph)

        def dfs(node, col):
            color[node] = col

            for nei in graph[node]:
                if color[nei] == 0:
                    if not dfs(nei, -col): #give opp. color to nei if not colored
                        return False
                
                elif color[node] == color[nei]:
                    return False

            return True

        for i in range(len(graph)):
            if color[i] == 0:
                if not dfs(i, 1):
                    return False
                
        return True