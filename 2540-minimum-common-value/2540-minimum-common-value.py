class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        if not set(nums1).intersection(set(nums2)):
            return -1
        return min(set(nums1).intersection(set(nums2)))