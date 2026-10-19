class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        next_greater={}
        for i in nums2:
            while stack and stack[-1]<i:
                next_greater[stack.pop()]=i
            stack.append(i)
        ans=[]
        for i in nums1:
            ans.append(next_greater.get(i,-1))
        return ans