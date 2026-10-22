class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        operators={"-","/","*","+"}
        for i in tokens:
            if stack and i in operators:
                num1=int(stack.pop())
                num2=int(stack.pop())
                if i=="+":
                    stack.append(num2+num1)
                elif i=="-":
                    stack.append(num2-num1)
                elif i=="*":
                    stack.append(num2*num1)
                elif i=="/":
                    stack.append(int(num2/num1))

            if i not in operators:
                stack.append(i)
            
            

        return int(stack[-1])