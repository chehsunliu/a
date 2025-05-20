# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        root = ListNode()

        ptr = root
        ptr1 = list1
        ptr2 = list2

        while ptr1 or ptr2:
            if ptr1 and ptr2:
                if ptr1.val < ptr2.val:
                    ptr.next = ptr1
                    ptr = ptr1
                    ptr1 = ptr1.next
                else:
                    ptr.next = ptr2
                    ptr = ptr2
                    ptr2 = ptr2.next

            elif ptr1:
                ptr.next = ptr1
                ptr = ptr1
                ptr1 = ptr1.next

            elif ptr2:
                ptr.next = ptr2
                ptr = ptr2
                ptr2 = ptr2.next

            else:
                assert True

        return root.next