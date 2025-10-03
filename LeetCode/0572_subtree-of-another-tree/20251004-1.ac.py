# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if not p and not q:
        return True

    if (p and not q) or (not p and q) or (p.val != q.val):
        return False

    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def f(node: TreeNode | None):
            if not node:
                return not subRoot
            return is_same_tree(node, subRoot) or f(node.left) or f(node.right)

        return f(root)
