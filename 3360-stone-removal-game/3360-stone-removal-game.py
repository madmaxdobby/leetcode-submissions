class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10:
            return False
        turn="a"
        for i in range(10,-1,-1):
            if n<i:
                break
            n=n-i
            if turn=="a":
                turn="b"
            else:
                turn="a"

        if turn=="a":
            return False
        else:
            return True



         