class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        output=[False]*len(candies)
        for i in range(len(candies)):
            sum=extraCandies+candies[i]
            if sum>=max(candies):
                output[i]=True
        return output
