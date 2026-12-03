# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        res = []

        def level(root):
            if root is None:
                return
            
            level(root.left)
            res.append(root.val)
            level(root.right)
        
        level(root)
        
        ans = float('inf')
        for i in range(1, len(res)):
            diff = res[i] - res[i-1]
            ans = min(diff, ans)
            
        return ans