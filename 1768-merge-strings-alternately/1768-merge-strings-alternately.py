class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s=[]
        for i ,j in zip(word1,word2):
            s.append(i)
            s.append(j)

        s.append(word1[len(word2):])
        s.append(word2[len(word1):])
        return "".join(s)
            