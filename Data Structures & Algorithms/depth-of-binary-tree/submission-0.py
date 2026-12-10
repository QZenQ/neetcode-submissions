# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        maxDepth = 0

        Q = []
        Q.append((root, 1))

        while Q:
            node, depth = Q.pop(0)            
            maxDepth = max(maxDepth, depth)

            if(node.left):
                Q.append((node.left, depth + 1))
                
            if(node.right):
                Q.append((node.right, depth + 1))

        return maxDepth

