# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        a  = ""

        def pre(root):
            nonlocal a

            if not root:
                return

            a+= str(root.val)
            
            if root.left or root.right:
                a+= "("  
                pre(root.left)
                a+= ")"

            if root.right:
                a+= "(" 
                pre(root.right)
                a+= ")"

        pre(root)
        return a
                
