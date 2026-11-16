class Solution:
    def digitSum(self, s: str, k: int) -> str:
        
        while len(s)>k:
            new=""
            for i in range(0,len(s),k):
                g=s[i:i+k]
                sum_=0
                for i in g:
                    sum_+=int(i)
                new+=str(sum_)
            s=new
        return s
            