# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if root.left is None  and root.right is None:
            return True
        if root.left is None or root.right is None:
            return False
        q=deque([root.left,root.right])

        while  q:
            # if len(q)<2:
            #     return False # this condition is not need as we always append 2 nodes at a time
            a=q.popleft()
            b=q.popleft()
            if a.val !=b.val:
                return False
            if a.left and b.right:
                q.append(a.left)
                q.append(b.right)
            elif a.left or b.right:
                return False
            if b.left and a.right:
                q.append(b.left)
                q.append(a.right)
            elif b.left or a.right:
                return False
        return True