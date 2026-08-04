class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #solving by using sliding window
        left=0
        d=set()
        max_len=0
        for right in range(len(s)):
            if s[right] in d:
                while s[right] in d:
                    d.remove(s[left])
                    left+=1
            d.add(s[right])
            max_len=max(max_len,len(d))
        return max_len
                