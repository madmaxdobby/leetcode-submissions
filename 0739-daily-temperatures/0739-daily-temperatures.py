class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack=[]
        ans=[0]*len(temperatures)

        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]]<temperatures[i]:
                pre_index=stack.pop()
                ans[pre_index]=i-pre_index
            stack.append(i)
        return ans


