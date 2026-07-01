class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        #two pointer 
        p1 = p2 = 0
        res = ""
        flag = True
        while(p1 < len(word1) and p2 < len(word2)):
            if flag:
                res += word1[p1]
                p1 += 1
                flag = False
            else:
                res += word2[p2]
                p2 += 1
                flag = True
        
        if p1 < len(word1):
            res +=word1[p1:]
            p1 += 1
        if p2 < len(word2):
            res += word2[p2:]
            p2 += 1
        
        return res
            

        