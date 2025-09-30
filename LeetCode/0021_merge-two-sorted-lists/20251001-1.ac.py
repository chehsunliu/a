# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        ptr = dummy

        while list1 or list2:
            if list1 and list2:
                if list1.val < list2.val:
                    target_list = list1
                    list1 = list1.next
                else:
                    target_list = list2
                    list2 = list2.next
            elif list1:
                target_list = list1
                list1 = list1.next
            else:
                target_list = list2
                list2 = list2.next

            ptr.next = target_list
            ptr = ptr.next

        return dummy.next