class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #two_pointer

        # -- Increase right or left pointer whichever is smaller 

        max_water = 0 # ans
        n = len(heights)
        left = 0
        right = n-1
        while(left < right):
            height = min(heights[right],heights[left])
            width = right - left
            max_water = max(height*width,max_water)
            if (heights[left] < heights[right]):
                left += 1
            else:
                right -= 1
        
        return max_water
            

        