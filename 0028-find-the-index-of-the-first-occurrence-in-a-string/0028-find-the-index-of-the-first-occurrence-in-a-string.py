class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(haystack)==1 and haystack==needle:
            return 0   
        i=0
        for j in range(len(needle),len(haystack)+1):
            if needle==haystack[i:j]:
                return i
            else:
                i+=1
        return -1