class Solution:
    def isPalindrome(self, x: int) -> bool:
        x=str(x)
        p=""
        for i in x:
            p=i+p

        if p==x:
            return True 
        else:
            return False