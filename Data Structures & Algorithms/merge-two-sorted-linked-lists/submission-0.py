# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        p1 = list1
        p2 = list2
        pre = dummy

        while p1 and p2:
            if(p1.val < p2.val):
                pre.next= p1
                pre = p1
                p1 = p1.next
            else:
                pre.next= p2
                pre = p2
                p2 = p2.next

        if not p1: 
            pre.next = p2
        else:
            pre.next = p1

        return dummy.next