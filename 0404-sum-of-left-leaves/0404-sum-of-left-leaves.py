# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if root.left is None and root.right is None:
            return 0
        q=deque([(root,None)])
        
        total=0
        while q:
                node,side=q.popleft()
                if side=="l" and node.right is None and node.left is None:
                    total+=node.val
                    continue
                if node.left:
                    q.append((node.left,"l"))
                if node.right:
                    q.append((node.right,"r"))
                
        return total
            
            