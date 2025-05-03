# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        r1, r2 = [], []
        f(root1, r1)
        f(root2, r2)
        return r1 == r2


def f(node: TreeNode | None, result: list[int]):
    if not node:
        return

    if not node.left and not node.right:
        result.append(node.val)
        return

    f(node.left, result)
    f(node.right, result)