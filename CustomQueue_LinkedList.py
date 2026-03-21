class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class CustomQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0
    
    def enqueue(self, value):
        new_node = Node(value)

        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        
        self.count += 1
    
    def dequeue(self):
        if self.front is None:
            raise IndexError("Queue is empty")
        
        removed_value = self.front.value
        self.front = self.front.next
        self.count -= 1

        if self.front is None:
            self.rear = None
        
        return removed_value
    
    def is_empty(self):
        return self.front is None
    
    def size(self):
        return self.count
    
    def peek(self):
        if self.front is None:
            raise IndexError("Queue is empty")
        return self.front.value

    
