class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        res = []
        ans = []

        def dfs(node):
            ans.append(node)

            if node == len(graph)-1:
                res.append(ans.copy())

            for nei in graph[node]:
                dfs(nei)
            
            ans.pop()
        
        dfs(0)
        return res