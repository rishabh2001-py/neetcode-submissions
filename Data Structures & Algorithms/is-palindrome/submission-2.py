class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        n_s = ""
        for i in s :
            if i.isalnum():
                n_s += i

        start = 0 
        end = len(n_s) - 1

        while(start<end):
            if n_s[start].lower() != n_s[end].lower():
                print(n_s[start],s[end])
                return False
            start +=1
            end -= 1
        return True
