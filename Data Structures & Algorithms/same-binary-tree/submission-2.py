# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        S1 = []
        S2 = []
        if p:
            S1 = [p]
        if q:
            S2 = [q]

        while S1 and S2:
            n1= S1.pop(0)
            n2 = S2.pop(0)
            
            print(n1.val)
            print(n2.val)

            if(n1.val != n2.val): return False

            if(n1.left and not n2.left): return False
            if(n1.right and not n2.right): return False

            if(n1.left):
                S1.append(n1.left)
            
            if(n1.right):
                S1.append(n1.right)

            if(n2.left):
                S2.append(n2.left)

            if(n2.right):
                S2.append(n2.right)

        print()
        print(len(S1))
        print(len(S2))
        if len(S1) == 0 and len(S2) == 0:
            return True
        return False

