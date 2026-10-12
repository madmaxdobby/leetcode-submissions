class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums=sorted(nums)
        result=[]
        
        
        for m in range(0,len(nums)):
            if m>0 and nums[m]==nums[m-1]:
                continue
            l=m+1
            r=len(nums)-1
            while l<r:
                threeSum=nums[m]+nums[l]+nums[r]
                if threeSum>0:
                    r-=1
                elif threeSum<0:
                    l+=1
                else:
                    result.append([nums[m],nums[l],nums[r]])
                    l+=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1
        return result



                


