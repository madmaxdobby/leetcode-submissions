class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[]
        for i in nums1:
            for j in nums2[nums2.index(i):]:
                if i<j:
                    ans.append(j)
                    break
            else:
                ans.append(-1)
        return ans
                
