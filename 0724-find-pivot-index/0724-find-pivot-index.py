class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n=len(nums)
        prefixSum=[0]*(n+1)
        for i in range(n):
            prefixSum[i+1]=prefixSum[i]+nums[i]

        for i in range(n):
            if prefixSum[i]==prefixSum[-1]-prefixSum[i+1]:
                return i
        return -1
