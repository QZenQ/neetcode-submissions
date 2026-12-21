# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.res = True
        
        def MaxHeight(root):
            if not root:
                return 0

            left = MaxHeight(root.left)
            right = MaxHeight(root.right)

            if(abs(left - right) > 1):
                self.res = False
            return 1 + max(left, right)

        MaxHeight(root)
        return self.res