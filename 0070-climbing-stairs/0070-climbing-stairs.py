class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {}

        def fun(i, n):
            if i == n: #Base case
                return 1
            
            if i > n: #Base case
                return 0
            
            if i in dp:
                return dp[i]

            dp[i] = fun(i+1, n) + fun(i+2, n)

            return dp[i]
        
        return fun(0, n)