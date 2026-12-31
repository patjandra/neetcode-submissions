class MinStack:

    def __init__(self):
        self.stack = []
        self.elements = []

    def push(self, val: int) -> None:
        heapq.heappush(self.elements, val)
        self.stack.append(val)

    def pop(self) -> None:
        self.elements.remove(self.stack.pop())
        heapq.heapify(self.elements)


    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.elements[0]
