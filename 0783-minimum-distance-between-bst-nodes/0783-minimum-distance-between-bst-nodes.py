# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        q=deque([root])
        l=[]
        while q:
            node=q.popleft()
            l.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        l.sort()
        min_res=float("inf")
        for i in range(0,len(l)-1):
            min_res=min(min_res,l[i+1]-l[i])

        return min_res
