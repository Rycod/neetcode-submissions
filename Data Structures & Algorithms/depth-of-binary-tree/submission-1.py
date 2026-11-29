# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0
        def dep(root):
            nonlocal depth
            if not root:
                return 0
            return max(1+dep(root.left), 1+dep(root.right))
        return dep(root)