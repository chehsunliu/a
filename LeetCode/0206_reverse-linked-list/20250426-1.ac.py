# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ptr = head
        ptr_prev = None

        while ptr is not None:
            ptr_next = ptr.next
            ptr.next = ptr_prev

            ptr_prev = ptr
            ptr = ptr_next

        return ptr_prev
