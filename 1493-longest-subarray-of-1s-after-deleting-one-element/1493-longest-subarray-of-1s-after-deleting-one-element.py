class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        i=0
        maxCount=0
        zeros=0
        
        for j in range(len(nums)):
            
            if nums[j]==0:
                zeros+=1
                
            if zeros<=1:
                maxCount=max(maxCount,j-i)
            if zeros>1:
                if nums[i]==0:
                    zeros-=1
                i+=1
        return maxCount


