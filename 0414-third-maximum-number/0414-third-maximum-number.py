class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]
        nums=sorted(list(set(nums)))
        for i in range(0,3):
            if len(nums)==i:
                return nums[len(nums)-i-1]
        return nums[-3]