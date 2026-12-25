class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        dp = {}

        def fun(i, j):
            if j == 0 or j == i:
                return 1
            
            if (i, j) in dp:
                return dp[(i, j)]
            
            dp[(i, j)] = fun(i-1, j-1) + fun(i-1, j)
            return dp[(i, j)]
        
        ans = []
        
        for i in range(numRows):
            row = []

            for j in range(i+1):
                row.append(fun(i, j))
            
            ans.append(row)
        
        return ans