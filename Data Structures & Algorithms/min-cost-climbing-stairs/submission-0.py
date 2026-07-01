class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [0] * (n+1)
        # [1,2,1,2,1,1,1]
        #
        #
        for i in range(2,n+1):
            one_step_cost = dp[i-1] + cost[i-1]
            two_step_cost = dp[i-2] + cost[i-2]
            dp[i] = min(one_step_cost,two_step_cost)
        
        return dp[n]

        