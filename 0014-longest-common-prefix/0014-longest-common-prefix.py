class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        prefix = ""
        k = 0

        for letter in strs[0]:
            for word in strs:
                if k >= len(word) or letter != word[k]:
                    return prefix

            prefix += letter
            k += 1

        return prefix