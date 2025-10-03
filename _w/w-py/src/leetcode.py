# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        ans = True

        def f(node: TreeNode | None):
            nonlocal ans

            if not node:
                return 0

            d1 = f(node.left)
            d2 = f(node.right)
            ans = ans and abs(d1 - d2) <= 1

            return 1 + max(d1, d2)

        f(root)
        return ans