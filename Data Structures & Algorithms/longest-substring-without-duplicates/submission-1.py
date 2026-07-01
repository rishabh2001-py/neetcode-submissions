class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding_window

        left = 0
        s_sett = set()
        max_window = 0
        for right in range(len(s)):
            while s[right] in s_sett:
                s_sett.remove(s[left])
                left+=1
            max_window = max(max_window,right - left + 1)
            s_sett.add(s[right])
            print(s[left:right+1])
        
        return max_window
        