class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        res=0
        arr2.sort()
        for i in arr1:
            x=bisect.bisect_left(arr2,(i-d))
            if x==len(arr2) or arr2[x]>i+d:
                res+=1
        return res