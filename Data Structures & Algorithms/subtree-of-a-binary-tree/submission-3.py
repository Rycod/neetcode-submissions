# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(main, sub):
            if not main and not sub:
                return True
            if not main or not sub or main.val != sub.val:
                return False
            return sameTree(main.left, sub.left) and sameTree(main.right, sub.right)
        is_sub = False
        if not subRoot:
            return True
        if not root:
            return False
        if root.val == subRoot.val:
            is_sub |= sameTree(root, subRoot)
        is_sub |= self.isSubtree(root.left, subRoot)
        is_sub |= self.isSubtree(root.right, subRoot)
        return is_sub 