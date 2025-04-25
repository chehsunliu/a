# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None:
            return False

        ptr1 = head
        ptr2 = head

        while ptr1 and ptr2:
            ptr1 = ptr1.next
            ptr2 = ptr2.next

            if not ptr2:
                break

            ptr2 = ptr2.next
            if not ptr1 or not ptr2:
                break

            if id(ptr1) == id(ptr2):
                return True

        return False