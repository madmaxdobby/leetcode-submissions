class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack=[]
        ans=[]
        next_warmer_day_index={}
        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]]<temperatures[i] :
                next_warmer_day_index[stack.pop()]=i
            stack.append(i)

        for i in range(len(temperatures)):
            if i in next_warmer_day_index:
                ans.append(abs(i-next_warmer_day_index[i]))
            else:
                ans.append(0)
        return ans