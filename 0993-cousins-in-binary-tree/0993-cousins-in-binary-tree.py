# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        q=deque([root])
        t={x,y}
        while q:
            s=len(q)
            l=[]
            for _ in range(s):
                node=q.popleft()
                if node.left:
                    q.append(node.left)
                    l.append(node.left.val)
                if node.right:
                    q.append(node.right)
                    l.append(node.right.val)
                if node.left and node.right:
                    if node.left.val in t and node.right.val  in t:
                        return False
            if t.issubset(l):
                return True
            elif x in l and y not in l:
                return False
            elif x not in l and y in l:
                return False

                