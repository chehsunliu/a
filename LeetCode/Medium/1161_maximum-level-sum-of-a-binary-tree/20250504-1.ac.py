# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        ans, current_level = 1, 1
        max_sum, current_sum = root.val, 0

        queue = deque()
        queue.append((current_level, root))

        while queue:
            level, node = queue.popleft()
            if not node:
                continue

            if level == current_level:
                current_sum += node.val
            else:
                if current_sum > max_sum:
                    max_sum = current_sum
                    ans = current_level
                current_level = level
                current_sum = node.val

            queue.append((level + 1, node.left))
            queue.append((level + 1, node.right))

        if current_sum > max_sum:
            max_sum = current_sum
            ans = current_level

        return ans

#                 989
#           x          10250
#    98693    -89388   x   x
# x    32127

#     -100
#   -200   -300
# -20  -5   -10 x
