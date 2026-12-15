# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        dummy = ListNode()
        dummy.next = slow.next

        slow.next = None

        pre = None
        cn = dummy.next
        

        while cn:
            post = cn.next
            cn.next = pre

            pre = cn
            cn = post

        
        ol = head

        while pre:
            print(ol.val)
            postF = ol.next
            postL = pre.next

            ol.next = pre
            pre.next = postF

            pre = postL
            ol = postF
            dummy = head
            




