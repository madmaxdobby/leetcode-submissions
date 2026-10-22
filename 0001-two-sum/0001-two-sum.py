class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # dolving this question using hash map ie dictionary
        d={}
        for i , a in enumerate(nums):
            c=target-a

            if c in d:
                return [d[c],i]
            d[a]=i