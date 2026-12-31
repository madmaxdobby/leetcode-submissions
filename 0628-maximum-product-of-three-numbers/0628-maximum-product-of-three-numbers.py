class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        p=nums[-1]
        return max(nums[0]*nums[1]*p,nums[-2]*nums[-3]*p)

