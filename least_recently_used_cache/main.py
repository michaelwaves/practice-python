class LRUCache:
    def __init__(self, capacity:int):
        self.capacity = capacity
        self.cache = {}
        self.usage = []

    def get(self, key):
        if key not in self.cache:
            return -1
        self.usage.remove(key)
        self.usage.append(key)
        return self.cache[key]
    
    def put(self, key, value):
        if key in self.cache:
            self.cache[key] = value
            self.usage.remove(key)
            self.usage.append(key)
        else:
            if len(self.cache)>=self.capacity:
                lru = self.usage.pop(0)
                del self.cache[lru]
            self.cache[key]=value
            self.usage.append(key)

    # Example usage
if __name__ == "__main__":
    lru = LRUCache(3)
    lru.put("a", 1)
    lru.put("b", 2)
    lru.put("c", 3)

    print(lru.get("a"))  # 1
    lru.put("d", 4)      # evicts "b"
    print(lru.get("b"))  # -1
    print(lru.get("c"))  # 3