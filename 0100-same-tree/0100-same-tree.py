# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if q is None and p is None:
            return True
        if q is None or p is None:
            return False
        
        i=deque([p])
        j=deque([q])
        while i and j:
            node1=i.popleft()
            node2=j.popleft()
            if node1.val != node2.val:
                return False
            if node1.left and node2.left:
                i.append(node1.left)
                j.append(node2.left)
            elif node1.left or node2.left:
                return False
            if node1.right and node2.right:
                i.append(node1.right)
                j.append(node2.right)
            elif node1.right or node2.right:
                return False
        return True