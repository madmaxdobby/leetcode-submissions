class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        result=1
        n=len(nums)
        i=1
        while i <= n:
            if n%i==0:
                result+=pow(nums[i-1],2)
            i+=1
        return result-1