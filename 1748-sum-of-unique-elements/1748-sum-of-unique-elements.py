class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        unique=set()
        repeated=set()
        for i in nums:
            if i not in unique and i not in repeated:
                unique.add(i)
            elif i in unique:
                unique.remove(i)
                repeated.add(i)
        return sum(unique)