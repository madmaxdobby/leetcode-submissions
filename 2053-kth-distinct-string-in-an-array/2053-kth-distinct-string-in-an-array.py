class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h=defaultdict(int)
        s=set()
        res=[]
        for i in arr:
            h[i]+=1
        for i in arr:
            if h[i]==1:
                s.add(i)
        for i in arr:
            if i in s:
                res.append(i)
        print(res)
        if k<=len(res):
            return res[k-1]
        else:
            return ""

            
            
            
            