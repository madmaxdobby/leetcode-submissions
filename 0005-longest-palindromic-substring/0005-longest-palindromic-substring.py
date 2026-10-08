class Solution:
    def longestPalindrome(self, s: str) -> str:

        max_len = 0
        start = 0
        end = 0

        for i in range(len(s)):

            # Odd palindrome
            left = i
            right = i

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1

            # After loop, left and right have gone
            # one step too far.
            s1 = left + 1
            e1 = right - 1

            len1 = e1 - s1 + 1

            if len1 > max_len:
                max_len = len1
                start = s1
                end = e1


            # Even palindrome
            left = i
            right = i + 1

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1

            s2 = left + 1
            e2 = right - 1

            len2 = e2 - s2 + 1

            if len2 > max_len:
                max_len = len2
                start = s2
                end = e2

        return s[start:end+1]
        


            

           

            
            


        
        
            
        