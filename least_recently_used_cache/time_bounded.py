from collections import OrderedDict
from time import time

class TimeBoundedLRU:
    def __init__(self, func, maxsize=128, maxage=30) -> None:
        self.cache = OrderedDict()
        self.func = func
        self.maxsize = maxsize
        self.maxage = maxage

    def __call__(self, *args):
        if args in self.cache:
            self.cache.move_to_end(args)
            timestamp, result = self.cache[args]
            if time()-timestamp <=self.maxage:
                return result
        result = self.func(*args)
        self.cache[args] = time(), result
        if len(self.cache) > self.maxsize:
            self.cache.popitem(last=False)
        return result

@TimeBoundedLRU
def add(a,b):
    print(f"Computing {a}+{b}")
    return a+b

if __name__=="__main__":
    print(add(2,3))
    print(add(2,3))
    print(add(2,1))