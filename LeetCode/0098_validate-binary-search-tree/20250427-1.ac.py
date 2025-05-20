# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def f(node: TreeNode):
            if not node.left and not node.right:
                return node.val, node.val, True

            val_min, val_max = node.val, node.val
            is_valid = True

            if node.left:
                val_left_min, val_left_max, is_left_valid = f(node.left)
                is_valid = is_valid and is_left_valid and val_left_min < node.val and val_left_max < node.val

                val_min = min(val_left_min, val_min)
                val_max = max(val_left_max, val_max)

            if node.right:
                val_right_min, val_right_max, is_right_valid = f(node.right)
                is_valid = is_valid and is_right_valid and val_right_min > node.val and val_right_max > node.val

                val_min = min(val_right_min, val_min)
                val_max = max(val_right_max, val_max)

            return val_min, val_max, is_valid

        _, _, is_valid = f(root)
        return is_valid
