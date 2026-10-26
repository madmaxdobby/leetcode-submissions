class MinStack:

    def __init__(self):
        self.min_stack=[]
        self.stack=[]

    def push(self, value: int) -> None:
        if not self.min_stack:
            self.min_stack.append(value)
        elif self.min_stack and self.min_stack[-1]>=value:
            self.min_stack.append(value)
        self.stack.append(value)
        
    def pop(self) -> None:
        num=self.stack.pop()
        if  self.min_stack and num==self.min_stack[-1]:
            self.min_stack.pop()


    def top(self) -> int:
        top=self.stack[-1]
        return top

    def getMin(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
        else:
            return None
        
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()