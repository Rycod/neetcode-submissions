class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def dfs(root):
            if not root:
                return 0
            return 1 + max(dfs(root.left), dfs(root.right))
        return dfs(root)