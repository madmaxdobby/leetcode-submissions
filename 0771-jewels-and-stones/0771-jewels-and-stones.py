class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        dic=dict.fromkeys(set(jewels),0)
        for i in stones:
            if i in dic:
                dic[i]+=1
        return sum(dic.values())
