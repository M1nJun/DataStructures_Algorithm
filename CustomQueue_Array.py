class CustomQueue:
    def __init__(self):
        self.arr = []
    
    def enqueue(self, value):
        self.arr.append(value)
    
    def dequeue(self):
        if len(self.arr) == 0:
            raise IndexError("Queue is empty")
        
        front_val = self.arr[0]
        del self.arr[0]
        return front_val

    def is_empty(self):
        return len(self.arr) == 0

    def size(self):
        return len(self.arr)