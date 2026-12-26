class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # h=defaultdict(int)
        # for i in bulbs:
        #     h[i]+=1
        # keys=h.keys()
        # res=[]
        # for i in keys:
        #     if h[i]%2!=0:
        #         res.append(i)
        # return sorted(res)

        # another solution (more pythonic)
        on=[False]*101
        for i in bulbs:
            on[i]= not on[i]
        return [i for i,x in enumerate(on) if x]    