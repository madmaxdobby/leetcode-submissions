class Solution:
    def longestPalindrome(self, s: str) -> int:
        table=dict.fromkeys(set(s))
        l=0
        odd=False
        for i in table.keys():
            table[i]=s.count(i)
        for i in table.values():
            if i%2==0:
                l+=i
            else:
                l+=i-1
                odd=True
        if odd:
            l+=1
        return l
       
    
