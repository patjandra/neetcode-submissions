class MinStack:

    def __init__(self):
        self.stack = []
        self.elements = []

    def push(self, val: int) -> None:
        if not self.elements:
            self.elements.append(val)
        else:
            self.elements.append(min(val, self.elements[-1]))
        
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.elements.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.elements[-1]
