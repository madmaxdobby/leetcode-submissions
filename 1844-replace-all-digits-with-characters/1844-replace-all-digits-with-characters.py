class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c,x):
            a="abcdefghijklmnopqrstuvwxyz"
            return a[a.index(c)+x]
        if len(s)==1:
            return s
        s=list(s)
        for i in range(1,len(s),2):
            s[i]=shift(s[i-1],int(s[i]))
        return "".join(s)