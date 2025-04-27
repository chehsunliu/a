# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        _, ans = f(root)
        return ans


def f(node: TreeNode | None):
    if not node:
        return 0, True

    d1, a1 = f(node.left)
    d2, a2 = f(node.right)

    return max(d1, d2) + 1, a1 and a2 and abs(d1 - d2) <= 1