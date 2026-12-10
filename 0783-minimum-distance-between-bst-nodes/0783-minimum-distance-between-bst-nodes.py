# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        res = []

        def inorder(root):
            if root is None:
                return 0
            
            inorder(root.left)
            res.append(root.val)
            inorder(root.right)

        inorder(root)

        min_diff = float('inf')

        for i in range(len(res)-1):
            min_diff = min(min_diff, res[i+1] - res[i])

        return min_diff