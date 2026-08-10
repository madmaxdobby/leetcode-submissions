class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.strip().lower().replace(" ","")
        if len(s)==0 or len(s)==1:
            return True
        print(s)
        left=0
        right=len(s)-1
        while left<right:
            if not (s[left].isalnum()):
                left+=1
            if not(s[right].isalnum()):
                right-=1
            if s[left]!=s[right] and s[left].isalnum() and s[right].isalnum():
                return False
            if s[right].isalnum() and s[left].isalnum():
                left+=1
                right-=1

        return True