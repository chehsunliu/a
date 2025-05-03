# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        ps = []
        counts = {}
        ans = 0

        def f(node: TreeNode | None):
            nonlocal ps, ans

            if not node:
                return

            v = node.val + (ps[-1] if ps else 0)
            if v - targetSum in counts:
                ans += counts[v - targetSum]
            if v == targetSum:
                ans += 1

            ps.append(v)
            counts[v] = counts.get(v, 0) + 1

            f(node.left)
            f(node.right)

            ps.pop()
            counts[v] -= 1
            if counts[v] == 0:
                del counts[v]

        f(root)
        return ans