# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = [0]
        f(root, -10001, ans)
        return ans[0]


def f(node: TreeNode | None, mx: int, ans: list[int]):
    if not node:
        return

    ans[0] += node.val >= mx
    mx = max(mx, node.val)
    f(node.left, mx, ans)
    f(node.right, mx, ans)