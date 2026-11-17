class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # solving this question using hash map ie dictionary
        # two pointer will nor work because to get the solution we need to sort the array and idf  we do so then we would not be able to preserve the original index
        dic={}
        for i , a in enumerate(nums):
            b=target-a
            if b in dic:
                return [dic[b],i]
            dic[a]=i