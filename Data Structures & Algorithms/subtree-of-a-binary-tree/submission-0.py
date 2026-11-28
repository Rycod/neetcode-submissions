# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def samesame(r, s):
            if not s and not r:
                return True
            if not s or not r:
                return False
            if s.val == r.val:
                return samesame(s.left, r.left) and samesame(s.right, r.right)
            else:
                return False
        if not subRoot:
            return True
        if not root:
            return False
        if root.val == subRoot.val:
            if samesame(root, subRoot): return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)