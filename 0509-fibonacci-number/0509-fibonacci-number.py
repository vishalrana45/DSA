class Solution:
    def fib(self, n: int) -> int:
        dp = {}

        def fun(n):
            if n <= 1:
                return n
        
            if n in dp:
                return dp[n]
        
            dp[n] = fun(n-1) + fun(n-2)
            return dp[n]
        
        return fun(n)