class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        n=len(gain)
        prefix=[0]*(n+1)
        for i in range(1,n+1):
            prefix[i]=prefix[i-1]+gain[i-1]
        return max(prefix)