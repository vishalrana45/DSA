"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        res = {}
        ans = []
        visited = set()

        q = deque()
        q.append(node)
        res[node] = Node(node.val)
        visited.add(node)


        while q:
            node = q.popleft()
            ans.append(res[node])

            for nei in node.neighbors:
                if nei not in visited:
                    visited.add(nei)
                    q.append(nei)
                    res[nei] = Node(nei.val)

                res[node].neighbors.append(res[nei])
                    
        return ans[0] if ans else None