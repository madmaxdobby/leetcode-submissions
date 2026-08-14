class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans=[1]*len(nums)
        prefix=[1]
        answer=[1]*len(nums)
        for i in range(1,len(nums)):
            prefix.append(nums[i-1]*prefix[i-1])

        suffix=[1]*len(nums)

        for i in range(len(nums)-2,-1,-1):
            suffix[i]=suffix[i+1]*nums[i+1]

        for i in range(len(nums)):
            answer[i]=prefix[i]*suffix[i]

        return answer
