class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        
        left=[]
        ans=[0]*len(nums)
        presum=0
        for i in nums:
            left.append(presum)
            presum+=i
        rightsum=0
        for i in range(len(nums)-1,-1,-1):
            ans[i]=abs(left[i]-rightsum)
            rightsum+=nums[i]
        return ans

                
            