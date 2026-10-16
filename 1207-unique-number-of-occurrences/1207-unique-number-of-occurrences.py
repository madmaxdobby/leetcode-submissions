class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        hashmap={}
        for i in range(len(arr)):
            if arr[i] not in hashmap.keys():
                hashmap[arr[i]]=0
            hashmap[arr[i]]=hashmap[arr[i]]+1
        print(hashmap)
        
        if len(set(hashmap.values()))==len(hashmap.values()):
            return True
        else:
            return False
            