class Solution:
    def makeGood(self, s: str) -> str:
        stack=[]
        for i in s:
            if stack and stack[-1].isupper() and i.islower():
                if stack[-1]==i.upper():
                    stack.pop()
                else:
                    stack.append(i)
            elif stack and stack[-1].islower() and i.isupper():
                if stack[-1]==i.lower():
                    stack.pop()
                else:
                    stack.append(i)
            else:
                stack.append(i)

        return "".join(stack)
        
            
            
