class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        dp = {}

        def fun(s):
            if s in dp:
                return dp[s]
            
            ans = []
            for i in range(len(s)):

                if s[i] in "+-*":
                    left = fun(s[:i])
                    right = fun(s[i+1:])

                    for x in left:
                        for y in right:

                            if s[i] == "+":
                                ans.append(x+y)
                            
                            elif s[i] == "-":
                                ans.append(x-y)
                            
                            else:
                                ans.append(x*y)
                            
            #If no operator, it's a number
            if not ans:
                ans = [int(s)]
        
            dp[s] = ans #Save in dp for further cal..

            return ans
            
        return fun(expression)