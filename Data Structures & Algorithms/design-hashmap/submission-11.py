class MyHashMap:

    def __init__(self):
        self.size = 1000
        self.hm = [[] for i in range(self.size)]

    def put(self, key: int, value: int) -> None:
        print("put", key, value, self.hm)
        for i in range(len(self.hm[key%self.size])):
            k, _ = self.hm[key%self.size][i]
            if k == key:
                self.hm[key%self.size][i][1] = value
                return
        self.hm[key%self.size].append([key, value])


    def get(self, key: int) -> int:
        print("get", key, self.hm)
        for [k,v] in self.hm[key%self.size]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        print("remove", key, self.hm)
        for i in range(len(self.hm[key%self.size])):
            k, _ = self.hm[key%self.size][i]
            if k == key:
                del self.hm[key%self.size][i]
                return

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)