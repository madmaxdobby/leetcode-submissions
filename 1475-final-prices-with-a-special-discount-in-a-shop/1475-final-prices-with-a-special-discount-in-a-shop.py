class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans=prices
        stack=[]
        for i in range(len(prices)):
            while stack and prices[stack[-1]]>=prices[i]:
                ans[stack[-1]]=prices[stack[-1]]-prices[i]
                stack.pop()
            stack.append(i)

        return ans