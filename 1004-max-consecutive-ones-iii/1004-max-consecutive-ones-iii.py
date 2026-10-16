class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i=0
      
        maxCon=0
        zeros=0
        for j in range(len(nums)):
            if nums[j]==0:
                zeros+=1
            while zeros>k:
                if nums[i]==0:
                    zeros-=1
                i+=1
            maxCon=max(maxCon,j-i+1)
        return maxCon

