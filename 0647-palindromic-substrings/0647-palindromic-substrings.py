class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        @lru_cache(None)
        def fun(i, j):
            if i >= j:
                return True
            
            if s[i] != s[j]:
                return False
            
            return fun(i+1, j-1)
        
        count = 0

        for i in range(n):
            for j in range(i, n):
                if fun(i, j):
                    count += 1
            
        return count