# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        ans = 0
        def f(node: TreeNode | None, from_root: bool, is_left: bool, count: int):
            nonlocal ans

            if not node:
                ans = max(ans, count)
                return

            if from_root:
                f(node.left, False, True, 1)
                f(node.right, False, False, 1)
                return

            if is_left:
                f(node.left, False, True, 1)
                f(node.right, False, False, count + 1)

            else:
                f(node.left, False, True, count + 1)
                f(node.right, False, False, 1)

        f(root, True, True, 0)
        return ans - 1