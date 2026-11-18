class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        res=[]
        x= bisect.bisect_left(nums,target)
        for i in range(x,len(nums)):
            if nums[i]==target:
                res.append(i)
            else:
                break
        return res