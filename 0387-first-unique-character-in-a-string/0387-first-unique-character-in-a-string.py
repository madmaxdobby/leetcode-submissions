class Solution:
    def firstUniqChar(self, s: str) -> int:
        d=dict.fromkeys(set(s),0)
        for i in s:
            d[i]=d.get(i)+1
        for i in range(len(s)):
            if d[s[i]]==1:
                return i
        return -1