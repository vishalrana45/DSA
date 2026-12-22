class Solution:
    def fib(self, n: int) -> int:
        dp = {}

        if n <= 1:
            return n
        
        if n in dp:
            return dp[n]
        
        dp[n] = self.fib(n-1) + self.fib(n-2)
        return dp[n]