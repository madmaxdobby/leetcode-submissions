class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        def desc(nums):
            pre=float("INF")
            for i in nums:
                if i>pre:
                    return False
                pre=i
            return  True
        def asc(nums):
            pre=-float("INF")
            for i in nums:
                if i<pre:
                    return False
                pre=i
            return True

        return (asc(nums) or desc(nums))

       