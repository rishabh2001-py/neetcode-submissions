class Solution:
    def rob(self, nums: List[int]) -> int:
        # -- [2,9,8,3,6]
        # -- 
        # -- dp = [0,0,0,0,0]
        # --  [5,1,2,10,6,2,7,9,3,1]
        #dp --[5,5,7,15,15,17,22,24,23]
        
        n = len(nums)
        if n == 1:
            return nums[0]
        dp = [0] * n 
        dp[0] = nums[0]
        for i in range(1,n):
            if i > 1 : 
                dp[i] = max(nums[i] + dp[i-2],dp[i-1])
            else:
                 dp[i] = max(dp[i-1],nums[i]) 
        return dp[n-1]

            


        