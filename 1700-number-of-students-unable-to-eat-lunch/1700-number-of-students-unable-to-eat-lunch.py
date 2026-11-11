class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q=deque(students)
        s=deque(sandwiches)
        count=0
        while q and count<len(q):
            if q[0]==s[0]:
                count=0
                s.popleft()
                q.popleft()
            else:
                count+=1
                q.append(q.popleft())

        return len(q)