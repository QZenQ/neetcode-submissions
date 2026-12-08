# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:


        pre = None       
        
        cn = head

        while cn:
            
            post = cn.next
            cn.next= pre
            
            
            pre = cn
            cn = post

               
        return pre
