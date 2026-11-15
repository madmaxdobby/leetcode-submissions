class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        even=1
        odd=0
        mod=(10**9)+7
        ans=0
        prefix=0

        for i in arr:
            prefix+=i
            if prefix%2==0:
                ans+=odd
                even+=1
            else:
                ans+=even
                odd+=1
        return ans%mod