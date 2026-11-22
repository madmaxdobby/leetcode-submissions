class Solution:
    def checkString(self, s: str) -> bool:
        last="a"
        for i in s:
            if i=="b" and last!="b":
                last="b"
            if last!=i:
                return False
        return True
            

            