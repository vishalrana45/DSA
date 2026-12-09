# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:

        def dfs(node, res):
            if not node:
                return

            if not node.left and not node.right:
                res.append(node.val)
                return

            dfs(node.left, res)
            dfs(node.right, res)

        res1 = []
        res2 = []

        dfs(root1, res1)
        dfs(root2, res2)

        return res1 == res2