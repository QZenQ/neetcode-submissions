"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #dummy = Node()
        #headC = dummy
        curr = head
        stack = []
        tracker = {}




        while curr:
            node = Node(curr.val, None, None)
            stack.append(node)

            tracker[curr] = node
            curr = curr.next
        

        
        while stack:
            curr = stack.pop()             
            
            if stack:
                stack[-1].next = curr
        res = curr

        while head:
            rand = None

            if head.random in tracker:
                rand = tracker[head.random]

            curr.random = rand

            head = head.next
            curr = curr.next
        
        return res
