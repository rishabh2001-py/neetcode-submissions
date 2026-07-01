class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        right = [0] * n
        left = [0] * n
        #left_max
        curr_max = -1
        for i in range(len(height)):
            curr_max = max(curr_max,height[i])
            left[i] = curr_max
        curr_max = -1
        for i in range(len(height)-1,-1,-1):
            curr_max = max(curr_max,height[i])
            right[i] = curr_max

        #Calculate_area_of_water
        total_area = 0
        for i in range(n):
            total_area += min(right[i],left[i]) - height[i]
        
        return total_area




        

        