class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        
       
        
        
        count=0
        for letter in set(word):
            if letter.islower() and letter.upper() in set(word):
                count+=1
            
        return count
            
            