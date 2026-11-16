class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=[]
        if len(nums1)>len(nums2):
            for i in nums2:
                if i in nums1:
                    nums1.remove(i)
                    res.append(i)
        else:
            for i in nums1:
                if i in nums2:
                    nums2.remove(i)
                    res.append(i)
     
        return res
