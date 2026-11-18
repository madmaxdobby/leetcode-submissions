class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        res=0
        for i in arr1:
            cont=False
            for j in arr2:
                if abs(i-j)<=d:
                    cont=True
            if cont:
                continue
            res+=1
        return res
            
            