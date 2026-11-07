class MyHashMap:

    def __init__(self):
        self.hashtable=[]
        self.keys=[]

    def put(self, key: int, value: int) -> None:
        if key not in self.keys:
            self.keys.append(key)
            self.hashtable.append([key,value])
        else:
            for item in self.hashtable:
                if item[0]==key:
                    item[-1]=value


    def get(self, key: int) -> int:
        if key in self.keys:
            for item in self.hashtable:
                if item[0]==key:
                    return item[1]

        return -1
        

    def remove(self, key: int) -> None:
        if key in self.keys:
            self.keys.remove(key)
            for item in self.hashtable:
                if item[0]==key:
                    self.hashtable.remove(item)
        
            


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)