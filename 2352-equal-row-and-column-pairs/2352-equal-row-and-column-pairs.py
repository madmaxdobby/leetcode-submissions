class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rows={}
        count=0
        for i in grid:
            rows[tuple(i)]=rows.get(tuple(i),0)+1
        for i in range(len(grid)):
            col=[]
            for j in range(len(grid)):
                col.append(grid[j][i])
            count+=rows.get(tuple(col),0)
        return count

    
        