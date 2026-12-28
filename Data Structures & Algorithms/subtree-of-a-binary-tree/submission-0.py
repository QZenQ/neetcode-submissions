# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        snodes = []
        Q = [root]
        sr = subRoot
        self.res = False

        while Q:
            node = Q.pop()
            
            if node.val == sr.val:
                snodes.append(node)

            if node.left:
                Q.append(node.left)
            
            if node.right:
                Q.append(node.right)

        
        
             

        def SameTree(r1, r2):
                Q = [(r1, r2)]

                while Q:
                    t1, t2 = Q.pop()

                    if not t1 and not t2:
                        continue
                    
                    if not t1 or not t2 or t1.val != t2.val:
                        return False

                    Q.append((t1.left, t2.left))
                    Q.append((t1.right, t2.right))

                return True
                
        while snodes:
            root = snodes.pop()
            res = SameTree(root, subRoot)

            if res:
                return True

        return False
                
