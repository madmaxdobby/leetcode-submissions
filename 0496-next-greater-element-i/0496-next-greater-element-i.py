class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        d={}

        for i in nums2:
            while stack and stack[-1]<i:
                d[stack.pop()]=i

            stack.append(i)
        ans=[]
        for i in nums1:
            ans.append(d.get(i,-1))

        return ans 