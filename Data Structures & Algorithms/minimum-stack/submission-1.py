class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.mini) < 1:
            self.mini.append(val)
        else:
            if val <= self.mini[-1]:
                self.mini.append(val)

    def pop(self) -> None:
        value = self.stack.pop()
        if value == self.mini[-1]:
            self.mini.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mini[-1]
