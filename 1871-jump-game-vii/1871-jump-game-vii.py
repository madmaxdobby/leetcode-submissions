class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] != "0":
            return False
        n=len(s)
        dp=[False]*(n)
        dp[0]=True
        reach=0
        for i in range(1,n):
            if i- minJump >= 0:
                if dp[i-minJump]:
                    reach+=1
            if i-1-maxJump >=0:
                if dp[i-1-maxJump]:
                    reach-=1
            if s[i]=="0" and reach>0:
                dp[i]=True
        return dp[n-1]
        
        
