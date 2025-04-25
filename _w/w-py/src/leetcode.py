# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return

        queue = deque()

        ptr = head.next
        while ptr:
            queue.append(ptr)
            ptr = ptr.next

        ptr = head
        for i in range(len(queue)):
            if i % 2 == 0:
                node = queue.pop()

            else:
                node = queue.popleft()

            ptr.next = node
            ptr = node

        ptr.next = None
