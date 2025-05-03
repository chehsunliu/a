# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def f(node: TreeNode | None, target: TreeNode, ps) -> bool:
            if node is None:
                return False

            ps.append(node)

            if node == target:
                return True
            if f(node.left, target, ps):
                return True
            if f(node.right, target, ps):
                return True
            ps.pop()
            return False

        ps1, ps2 = deque(), deque()
        assert f(root, p, ps1)
        assert f(root, q, ps2)

        n = None
        while ps1 and ps2:
            n1 = ps1.popleft()
            n2 = ps2.popleft()
            if n1 != n2:
                break

            n = n1

        return n