# --- The Stack class from the previous response ---
class Stack:
    def __init__(self):
        self._items = []
    def push(self, element):
        self._items.append(element)
    def pop(self):
        if self.stackisempty():
            raise IndexError("pop from empty stack")
        return self._items.pop()
    def stackdepth(self):
        return len(self._items)
    def stackisempty(self):
        return len(self._items) == 0

# --- Queue implementation using two Stacks ---
class Queue:
    def __init__(self):
        # Initialize two stacks
        self.A = Stack()
        self.B = Stack()
        self.length = 0

    def enqueue(self, element):
        while not self.B.stackisempty():
            self.A.push(self.B.pop())
        
        self.A.push(element)
        self.length += 1

    def dequeue(self):
        if self.queueisempty():
            raise IndexError("dequeue from empty queue")

        if self.B.stackisempty():
            while not self.A.stackisempty():
                self.B.push(self.A.pop())
        
        self.length -= 1
        return self.B.pop()

    def queuelength(self):
        return self.length

    def queueisempty(self):
        return self.A.stackisempty() and self.B.stackisempty()

# --- Example Usage ---
if __name__ == "__main__":
    q = Queue()
    
    q.enqueue("First")
    q.enqueue("Second")
    q.enqueue("Third")

    print(f"Queue Length: {q.queuelength()}") # 3
    print(f"Dequeued: {q.dequeue()}")        # First
    print(f"Dequeued: {q.dequeue()}")        # Second
    
    q.enqueue("Fourth")
    print(f"Dequeued: {q.dequeue()}")        # Third
    print(f"Is empty? {q.queueisempty()}")   # False