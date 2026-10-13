class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        
        count=sum(1 for i in s[:k] if i in  {"a","e","i","o","u"})
        max_count=count
        for i in range(k,len(s)):
            if s[i-k] in  {"a","e","i","o","u"}:
                count-=1
            if s[i] in  {"a","e","i","o","u"}:
                count+=1
            max_count=max(max_count,count)
        return max_count
        
      
                    
    
        