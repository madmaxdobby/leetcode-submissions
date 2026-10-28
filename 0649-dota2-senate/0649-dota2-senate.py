from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r=deque()
        d=deque()
        n=len(senate)
        for i in range(n):
            if senate[i]=="R":
                r.append(i)
            else:
                d.append(i)
        # print(r,d)
        
        while d and r:
            a=r.popleft()
            b=d.popleft()
            if a<b:
                r.append(a+n)
                # print(r,d)
                
            else:
                d.append(b+n)
                # print(r,d)

        if not r:
            return "Dire"
        else:
            return "Radiant"
            
            
             
        
       
       
