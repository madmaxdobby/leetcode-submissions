class Solution:
    def decodeString(self, s: str) -> str:
        text = []
        nums = []
        k = 0
        cur = ""

        for i in s:
            if i.isdigit():
                k = k * 10 + int(i)

            elif i == "[":
                nums.append(k)
                text.append(cur)
                k = 0
                cur = ""

            elif i == "]":
                count = nums.pop()
                prev = text.pop()
                cur = prev + count * cur
            else:
                cur+=i

        return cur