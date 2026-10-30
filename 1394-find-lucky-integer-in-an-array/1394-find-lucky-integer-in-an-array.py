from collections import Counter
class Solution:
    def findLucky(self, arr: list[int]) -> int:
        hashmap=dict.fromkeys(set(arr),0)
        for i in hashmap.keys():
            hashmap[i]=arr.count(i)
        lucky=-1
        for i in hashmap.keys():
            if i==hashmap[i] and lucky<i:
                lucky=i
            
          
        return lucky
            