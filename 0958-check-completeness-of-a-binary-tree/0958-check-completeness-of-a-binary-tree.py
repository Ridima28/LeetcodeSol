# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isCompleteTree(self, root: TreeNode | None) -> bool:
        # if both subtree arre null->leafnode
        que = deque([root])
        found = False

        while que:
            node = que.popleft()

            if node is None:
                found = True
            else:
                if found is True:
                    return False
                que.append(node.left)
                que.append(node.right)

        return True