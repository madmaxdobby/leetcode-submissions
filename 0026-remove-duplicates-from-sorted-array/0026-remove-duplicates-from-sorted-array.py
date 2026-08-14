class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i=1
        dupli=nums[0]
        while i<len(nums):
            if nums[i]==dupli:
                del nums[i]
            else:
                dupli=nums[i]
                i+=1
        return i
        

        