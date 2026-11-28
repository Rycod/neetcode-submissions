# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        #Idea: first node between p and q
        if p.val > q.val:
            p, q = q, p
        qu = deque()
        qu.append(root)
        while qu:
            node = qu.popleft()
            # print(node.val)
            if p.val <= node.val <= q.val:
                return node
            if node.right and node.val < p.val:
                qu.append(node.right)
            if node.left and node.val > q.val:
                qu.append(node.left)
        return root