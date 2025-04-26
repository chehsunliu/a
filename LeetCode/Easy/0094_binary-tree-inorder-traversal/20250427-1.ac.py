# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        f(root, ans)
        return ans


def f(node: TreeNode | None, ans: list[int]):
    if not node:
        return

    f(node.left, ans)
    ans.append(node.val)
    f(node.right, ans)