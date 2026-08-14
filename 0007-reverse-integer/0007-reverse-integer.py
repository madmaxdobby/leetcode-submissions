class Solution:
    def reverse(self, x: int) -> int:
        
        
        ans=""
        if x<0:
            str_x=str(abs(x))
            for i in range(len(str_x)-1,-1,-1):
                ans+=str_x[i]
            if not(-2**31 <= int("-"+ans) <= 2**31 - 1):
                return 0
            return int("-"+ans)
        else:
            str_x=str(x)
            for i in range(len(str_x)-1,-1,-1):
                ans+=str_x[i]
            if not(-2**31 <= int(ans) <= 2**31 - 1):
                return 0
            return int(ans)
        