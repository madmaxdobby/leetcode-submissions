class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        j=len(nums)-1
        i=0
        nums=sorted(nums)
        count=0
        while i<j:
            if nums[i]+nums[j]==k:
                i+=1
                j-=1
                count+=1
            elif nums[i]+nums[j]>k:
                j-=1
            else:
                i+=1
        return count
        

            
        