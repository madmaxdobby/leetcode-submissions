class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        min_sum=[]
        for j in range(l,r+1):
            i=0
            k=j
            while k<=len(nums):
                s=sum(nums[i:k])
                if s>0:
                    min_sum.append(s)
                i+=1
                k+=1
            
        
        return min(min_sum) if min_sum else -1
