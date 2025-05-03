# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        odds = ptr1 = head
        evens = ptr2 = head.next

        while ptr1 and ptr2:
            ptr1_next = ptr2.next
            if ptr1_next is None:
                ptr1.next = None
                break
            ptr2_next = ptr1_next.next

            ptr1.next = ptr1_next
            ptr2.next = ptr2_next

            ptr1 = ptr1.next
            ptr2 = ptr2.next

        ptr1.next = evens
        return odds