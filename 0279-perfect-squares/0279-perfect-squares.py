class Solution:
    def numSquares(self, n: int) -> int:
        i=1
        squares=[]
        while i*i <=n:
            squares.append(i*i) 
            i+=1
        q=deque([n])
        visited={n}
        res=0
        while q:
            for _ in range(len(q)):
                curr=q.popleft()
                if curr==0:
                    return res
                for square in squares:
                    next_n=curr-square
                    if next_n>=0 and next_n not in visited:
                        visited.add(next_n)
                        q.append(next_n)
            res+=1
                

        