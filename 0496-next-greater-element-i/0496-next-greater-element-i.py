class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[]
        for i in nums1:
            index=nums2.index(i)
            for j in nums2[index:]:
                if i<j:
                    ans.append(j)
                    break
            else:
                ans.append(-1)
        return ans
                
