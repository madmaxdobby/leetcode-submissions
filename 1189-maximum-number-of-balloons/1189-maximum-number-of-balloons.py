class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        dic=dict.fromkeys({"b","a","l","o","n"},0)
        for i in text:
            if i=="l" or i=="o":
                dic[i]+=1/2
            elif i in dic.keys():
                dic[i]+=1

        if min(dic.values())==0:
            return 0
        else:
          
            return int(min(dic.values()))