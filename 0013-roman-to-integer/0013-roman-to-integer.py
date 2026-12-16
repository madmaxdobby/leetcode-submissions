class Solution:
    def romanToInt(self, s: str) -> int:
        hashmap={"I":1,"V":5,"X":10,"L":50,"C":100,"M":1000,"D":500}
        pre=0
        num=0
        for i in range(len(s)-1,-1,-1):
            if pre>hashmap[s[i]]:
                num-=hashmap[s[i]]
            else:
                num+=hashmap[s[i]]
            pre=hashmap[s[i]]
        return num