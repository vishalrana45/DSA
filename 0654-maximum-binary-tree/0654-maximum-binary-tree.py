# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]) -> TreeNode | None:
        if not nums:
            return None
        
        max_val = max(nums)
        root = TreeNode(max_val)
        max_ind = nums.index(max_val)

        left = nums[ : max_ind]
        right = nums[max_ind + 1 : ]

        root.left = self.constructMaximumBinaryTree(left)
        root.right = self.constructMaximumBinaryTree(right)

        return root