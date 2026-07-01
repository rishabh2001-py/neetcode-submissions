class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        alphabets = 26 * [0]

        for ch in s:
            alphabets[ord(ch) - ord('a')] += 1
        
        for ch in t:
            alphabets[ord(ch) - ord('a')] -= 1

        for count in alphabets:
            if count != 0:
                return False

        return True 


        