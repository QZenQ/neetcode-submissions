# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        mp = 1
        res = 0
        rem = 0
        dummy = ListNode()
        result = dummy
        while l1 or l2:        
            if l1:
                res = l1.val + res
            if l2:
                res = l2.val + res

            res = res + rem
            print(res)
            rem = 0
            if res > 9:
                res = res - 10
                rem = 1

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

            dummy.next = ListNode(res)
            dummy = dummy.next

            res = 0
        if rem == 1:
            dummy.next = ListNode(rem)

        return result.next

            

