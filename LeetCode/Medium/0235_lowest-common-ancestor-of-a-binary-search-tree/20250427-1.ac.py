# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        _, node = f(root, p, q)
        return node


def f(node: "TreeNode", p: "TreeNode", q: "TreeNode"):
    if not node:
        return 0, None

    count_l, node_l = f(node.left, p, q)
    if count_l == 2:
        return 2, node_l

    count_r, node_r = f(node.right, p, q)
    if count_r == 2:
        return 2, node_r

    if count_l == count_r == 1:
        return 2, node

    count = count_r + count_l + (id(node) == id(p) or id(node) == id(q))
    if count == 2:
        return 2, node
    else:
        return count, None