class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        res=[]
        for i in range(len(A)):
            s1=set(A[:i+1])
            s2=set(B[:i+1])
            res.append(len(s1.intersection(s2)))
        return res