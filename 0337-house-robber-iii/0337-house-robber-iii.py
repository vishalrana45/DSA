# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.memo = {}

    def rob(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        
        if root in self.memo:        
            return self.memo[root]
        
        take = root.val
        if root.left:
            take += self.rob(root.left.left) + self.rob(root.left.right)
        if root.right:
            take += self.rob(root.right.left) + self.rob(root.right.right)
        
        skip = self.rob(root.left) + self.rob(root.right)

        self.memo[root] = max(take, skip)
        return self.memo[root]