class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        def valid(a):
            count = 0
            for i in a:
                if i == "(":
                    count += 1
                elif i == ")":
                    count -= 1
                if count < 0:
                    return False
            return count == 0
        q=deque([s])
        visited={s}
        res=[]
        found=False
        while q:
            curr=q.popleft()
            if valid(curr):
                res.append(curr)
                found=True
            if found:
                continue
            
            for i in range(len(curr)):
                if curr[i] not in "()":
                    continue
                new_s=curr[:i]+curr[i+1:]
                if new_s not in visited:
                    visited.add(new_s)
                    q.append(new_s)
        return res

        
