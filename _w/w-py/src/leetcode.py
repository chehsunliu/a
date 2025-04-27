# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None

        if root.val != key:
            root.left = self.deleteNode(root.left, key)
            root.right = self.deleteNode(root.right, key)
            return root

        if root.left and root.right:
            ptr_prev = root.right
            ptr = root.right.left
            while ptr:
                ptr_prev = ptr
                ptr = ptr.left
            ptr_prev.left = root.left
            return root.right

        return root.left or root.right