class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a,b=0,0
        max_product=0
        for i in nums:
            if a<=abs(i) and b<abs(i):
                b=a
                a=abs(i)
            elif b<abs(i):
                b=abs(i)
            max_product=max(max_product,a*b)
        return max_product*10**5
            