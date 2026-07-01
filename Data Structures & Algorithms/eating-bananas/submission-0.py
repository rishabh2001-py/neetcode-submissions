import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        #Approach 
        # -- need to find the answer range 
        # -- it should be from lowest to maximum , at max(piles) will be maximum
        # Run a binary search on this range 
        # -- if mid satisfies the hour , move the search space to left
        # if not move the search space to right

        start = 1
        end = max(piles)
        while(start<=end):
            mid = (start+end) // 2
            if self.calchour(mid,piles,h):
                end = mid - 1
            else:
                start = mid + 1
        return start
    
    def calchour(self,rate,piles,h):

        total = 0
        for i in range(len(piles)):
            total += math.ceil(piles[i]/rate)
        print(total)
        if total <= h:
            return True
        
        return False
        








        