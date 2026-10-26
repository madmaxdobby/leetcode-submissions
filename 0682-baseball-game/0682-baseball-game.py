class Solution:
    def calPoints(self, operations: list[str]) -> int:
        # nums="0123456789"
        stack=[]
        for i in operations:
            
            if i=="C":
                stack.pop()
            elif i=="D":
                num=int(stack[-1])
                stack.append(num*2)
            elif i=="+":
                a=stack[-1]
                b=stack[-2]
                stack.append(b+a)
            else:
                stack.append(int(i))
            print(stack)
        
        return sum(stack) if len(stack)!=0 else 0

