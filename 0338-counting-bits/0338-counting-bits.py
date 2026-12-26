class Solution:
    def countBits(self, n: int) -> list[int]:
        dp = {0:0} #Because the binary representation of 0 is 0, and it contains zero 1s.

        def fun(i):
            if i in dp:
                return dp[i]
            
            dp[i] = fun(i // 2) + (i % 2)
            return dp[i]

        ans = []

        for i in range(n+1):
            ans.append(fun(i))
        
        return ans