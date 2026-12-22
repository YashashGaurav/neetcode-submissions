class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity: int = capacity
        self.length: int = 0
        self.arr: list = []

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.length == self.capacity:
            self.resize()
        self.arr += [n]
        self.length += 1

    def popback(self) -> int:
        ret = self.get(-1)
        self.arr = self.arr[:-1]
        self.length -= 1
        return ret

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity