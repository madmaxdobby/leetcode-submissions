class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        asc=sorted(nums)
        des=sorted(nums,reverse=True)
        

        if des==nums:
            return True
        elif asc==nums:
            return True
        else:
            return False
