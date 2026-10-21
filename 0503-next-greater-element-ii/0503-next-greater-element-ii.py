class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        n=len(nums)
        ans=[-1]*n
        for i in range(2*n):
            index=i%n
            while stack and nums[stack[-1]]<nums[index]:
                ans[stack.pop()]=nums[index]
            if i<n:
                stack.append(index)

        return ans

         

       
                
