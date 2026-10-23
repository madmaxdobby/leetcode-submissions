class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        ans=[None]*len(s)
        j=0
        for i in indices:
            ans[i]=s[j]
            j+=1
        return "".join(ans)