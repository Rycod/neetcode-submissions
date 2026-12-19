# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        res = 0
        def dfs(n):
            nonlocal res
            if not n:
                return 0
            r = dfs(n.right)
            l = dfs(n.left)
            res = max(res,r+l)
            return 1 + max(r,l)
        dfs(root)
        return res