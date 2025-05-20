# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        history = set()

        ptr = head
        while ptr:
            if id(ptr) in history:
                return ptr

            history.add(id(ptr))
            ptr = ptr.next

        return None