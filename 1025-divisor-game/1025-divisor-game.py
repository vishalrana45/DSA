class Solution:
    def divisorGame(self, n: int) -> bool:
        dp = {}

        def fun(i):
            if i == 1:
                return False
            
            if i in dp:
                return dp[i]
            
            for x in range(1, i):
                if i % x == 0:
                    if not fun(i-x):
                        dp[i] = True
                        return True
                    
            dp[i] = False
            return False
        
        return fun(n)