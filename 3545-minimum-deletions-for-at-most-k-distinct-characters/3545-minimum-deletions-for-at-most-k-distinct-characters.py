class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        h={}
        for i in s:
            if i not in h:
                h[i]=1
            else:
                h[i]=h.get(i)+1
        
        if k>=len(h):
            return 0
        val=0
        while True:
            if len(h)==k:
                return val
            min_key=min(h,key=h.get)
            val+=h.pop(min_key)
       

        
        