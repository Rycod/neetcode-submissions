# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # def isValid(sub):
        #     if not sub:
        #         return True
        #     if sub.left and sub.right:
        #         return sub.left.val < sub.val < sub.right.val
        #     if sub.left:
        #         return sub.left.val < sub.val
        #     if sub.right:
        #         return sub.right.val > sub.val
        #     return isValid(sub.left) and isValid(sub.right)
        # return isValid(root)
        prev = float('-inf')
        is_valid = True
        def inorder(root):
            nonlocal prev
            nonlocal is_valid
            if not root: return is_valid
            is_valid &= inorder(root.left)
            if root.val <= prev:
                return False
            prev = root.val
            is_valid &= inorder(root.right)
            return is_valid
        return inorder(root)
            