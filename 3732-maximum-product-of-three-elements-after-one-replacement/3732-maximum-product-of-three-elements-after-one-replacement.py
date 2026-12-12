class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product=float("-inf")
        nums.sort()
        i=0
        j=len(nums)-1
        while i<j:
            product=nums[i]*nums[j]
            if product>0:
                product*=pow(10,5)
            else:
                product*=pow(-10,5)
            if abs(nums[i])>abs(nums[j]):
                j-=1
            elif abs(nums[i])<abs(nums[j]):
                i+=1
            else:
                i+=1
                j-=1
            max_product=max(product,max_product)

        return max_product
            
            