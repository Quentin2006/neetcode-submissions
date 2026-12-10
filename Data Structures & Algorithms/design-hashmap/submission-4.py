class MyHashMap:

    def __init__(self):
        self.map = {}

    def put(self, key: int, value: int) -> None:
        self.map[key] = value

    def get(self, key: int) -> int:
        if self.map.get(key):
            return self.map.get(key)
        return -1

    def remove(self, key: int) -> None:
        print(self.map)
        if self.get(key) is not -1:
            del self.map[key]
        return
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)