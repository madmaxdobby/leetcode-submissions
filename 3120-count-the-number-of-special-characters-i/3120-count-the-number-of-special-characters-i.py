class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        word_set=set(word)
        new_word=list(word_set)
        print(word_set)
        print(new_word)
        
        count=0
        for letter in new_word:
            if letter.islower() and letter.upper() in word_set:
                count+=1
            if letter.isupper() and letter.lower() in word_set:
                count+=1
        return int(count/2)
            
            