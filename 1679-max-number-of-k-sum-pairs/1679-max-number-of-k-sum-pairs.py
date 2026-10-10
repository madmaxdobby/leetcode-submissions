class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        d=dict.fromkeys(set(nums),0)
        count=0
        for i in nums:
            j=k-i
            if int(d.get(j,0))>0:
                count+=1
                d[j]-=1
            else:
                d[i]=d.get(i)+1
        return count
