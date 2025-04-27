# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        groups = []
        queue = deque()
        queue.append((0, root))

        while len(queue) > 0:
            level, node = queue.popleft()
            if not node:
                continue

            if level >= len(groups):
                groups.append([])
            groups[level].append(node.val)

            queue.append((level + 1, node.left))
            queue.append((level + 1, node.right))

        return [vs[-1] for vs in groups]