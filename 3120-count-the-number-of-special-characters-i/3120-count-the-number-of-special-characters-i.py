class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        word_set=set(word)
       
        
        
        count=0
        for letter in word_set:
            if letter.islower() and letter.upper() in word_set:
                count+=1
            
        return count
            
            