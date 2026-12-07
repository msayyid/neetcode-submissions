class MyCircularQueue:

    def __init__(self, k: int):
        self.head = 0 # index of the next element to remove
        self.tail = 0 # index where the next element will be inserted
        self.k = k # max capacity
        self.size = 0 # current number of elements
        self.q = [-1] * self.k # fixed-size array 

    def enQueue(self, value: int) -> bool:
        # cannot insert if the queue is full
        if self.isFull():
            return False

        # insert at tail (the next available insertion position)
        self.q[self.tail] = value
        self.size += 1

        # move tial forward, wrapping back to 0 if needed
        self.tail = (self.tail + 1) % self.k
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        
        # remve the oldest element (at head)
        self.q[(self.head)] = -1

        # move head to the next element, wrapping if needed
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True

    def Front(self) -> int:
        # return the oldest element without removing it
        if self.isEmpty():
            return -1
        return self.q[self.head]

    def Rear(self) -> int:
        # return the newest element without removing it
        if self.isEmpty():
            return -1

        # tail points to the next insertion position
        # the last element is one position behind tail
        # modulo handles wraparound (- 1 % 3 = 2)
        return self.q[(self.tail -1) % self.k]
        

    def isEmpty(self) -> bool:
        if self.size == 0:
            return True
        return False

    def isFull(self) -> bool:
        if self.size == self.k:
            return True
        return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()