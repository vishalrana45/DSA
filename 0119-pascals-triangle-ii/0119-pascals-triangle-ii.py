class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        dp = {}

        def fun(i, j):
            if j == 0 or j == i:
                return 1
            
            if (i, j) in dp:
                return dp[(i, j)]
            
            dp[(i, j)] = fun(i-1, j-1) + fun(i-1, j)
            return dp[(i, j)]

        for i in range(rowIndex+1):
            ans = []
            for j in range(i+1):
                ans.append(fun(i, j))
        
        return ans