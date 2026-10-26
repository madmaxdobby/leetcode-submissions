class Solution:
    def calPoints(self, operations: list[str]) -> int:
        
        stack=[]
        for i in operations:
            
            if i=="C":
                stack.pop()
            elif i=="D":
                stack.append(stack[-1]*2)
            elif i=="+":
                stack.append(stack[-2]+stack[-1])
            else:
                stack.append(int(i))
            print(stack)
        
        return sum(stack) if len(stack)!=0 else 0

