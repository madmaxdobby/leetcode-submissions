# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        q=deque([root])
        res=[[root.val]]
        while q:
            size=len(q)
            level=[]
            for _ in range(size):
                node=q.popleft()
                if node.left :
                    q.append(node.left)
                    level.append(node.left.val)
                if node.right:
                    q.append(node.right)
                    level.append(node.right.val)
            if level:
                res.insert(0,level)
        return res