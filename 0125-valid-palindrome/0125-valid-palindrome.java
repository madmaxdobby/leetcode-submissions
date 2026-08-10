class Solution {
    public boolean isPalindrome(String s) {
        int start = 0;
        int last = s.length() - 1;
        
        while(start <= last) {
        
        
            char first = Character.toLowerCase(s.charAt(start));
            char end = Character.toLowerCase(s.charAt(last));
            if(!Character.isLetterOrDigit(first)){
                start ++;
                continue;
            }
            if(!Character.isLetterOrDigit(end)){
                last --;
                continue;
            }
            if(first != end){
                return false;
                
            }
            start ++;
            last --;
        }
        return true;
        
    }
}