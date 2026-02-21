from collections import deque

# --- The Queue class from the previous response ---
class Queue:
    def __init__(self):
        self._items = deque()
    def enqueue(self, item):
        self._items.append(item)
    def dequeue(self):
        if self.queueisempty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()
    def queuelength(self):
        return len(self._items)
    def queueisempty(self):
        return len(self._items) == 0

# --- The Stack implementation using two Queues ---
class Stack:
    def __init__(self):
        self.A = Queue()
        self.B = Queue()
        self.length = 0 

    def push(self, element):
        if self.A.queueisempty() and self.B.queueisempty():
            self.A.enqueue(element)
        elif not self.A.queueisempty():
            self.A.enqueue(element)
        else:
            self.B.enqueue(element)
        
        self.length += 1

    def pop(self):
        if self.stackisempty():
            raise IndexError("pop from empty stack")

        if not self.A.queueisempty():
            while self.A.queuelength() > 1:
                item = self.A.dequeue()
                self.B.enqueue(item)
            self.length -= 1
            return self.A.dequeue()

        else:
            while self.B.queuelength() > 1:
                item = self.B.dequeue()
                self.A.enqueue(item)
            self.length -= 1
            return self.B.dequeue()

    def stackisempty(self):
        return self.A.queueisempty() and self.B.queueisempty()

    def stack_depth(self):
        return self.length

# --- Example Usage ---
if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    s.push(30)

    print(f"Stack Depth: {s.stack_depth()}") # 3
    print(f"Popped: {s.pop()}")             # 30 (Last in, First out)
    print(f"Popped: {s.pop()}")             # 20
    print(f"Stack Depth: {s.stack_depth()}") # 1