class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        ans=[-1]*len(nums)
        for i in range(2*(len(nums))):
            index=i%len(nums)
            while stack and nums[stack[-1]]<nums[index]:
                ans[stack.pop()]=nums[index]
            if i<len(nums):
                stack.append(i)
        return ans