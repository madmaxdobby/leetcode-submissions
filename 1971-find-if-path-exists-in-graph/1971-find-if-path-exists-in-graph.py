class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        #lets make a adacancy list first
        graph=[[] for _ in range(n)]

        q=deque([source])
        visited={source}

        for i,j in edges:
            graph[i].append(j)
            graph[j].append(i)
        
        while q:
            node=q.popleft()
            if node==destination:
                return True
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    q.append(neighbour)
        return False
