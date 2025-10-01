# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0

        def f(node: TreeNode | None):
            nonlocal ans

            if not node:
                return 0

            d1, d2 = f(node.left), f(node.right)
            ans = max(ans, d1 + d2)
            return 1 + max(d1, d2)

        f(root)

        return ans