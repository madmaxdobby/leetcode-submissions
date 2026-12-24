class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n=len(nums)
        c=set(nums)
        res=[]  
        for i in range(1,n+1):
            if i not in c:
                res.append(i)
        return res

