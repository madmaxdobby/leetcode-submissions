class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        inc=1
        i=0
        max_inc=1
        for j in range(1,len(nums)):
            if nums[i]<nums[j]:
                inc+=1
                i+=1
                max_inc=max(inc,max_inc)
            else:
                inc=1
                i+=1
        dec=1
        i=0
        max_dec=1
        for j in range(1,len(nums)):
            if nums[i]>nums[j]:
                dec+=1
                i+=1
                max_dec=max(dec,max_dec)
            else:
                dec=1
                i+=1
        return max(max_inc,max_dec)
        