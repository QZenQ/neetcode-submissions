# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:


        pre = head       
        
        
        if(not head): return None
        cn = pre.next

        while cn:
            print(pre.val)
            post = cn.next
            cn.next= pre
            
            
            pre = cn
            cn = post

        head.next= None       
        return pre
