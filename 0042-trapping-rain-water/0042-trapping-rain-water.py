class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)

        if n == 0:
            return 0

        dp_left = {}
        dp_right = {}

        # Maximum height from index 0 to i
        def funleft(i):
            if i == 0:
                return height[0]
            
            if i in dp_left:
                return dp_left[i]
            
            dp_left[i] = max(funleft(i-1), height[i])
            return dp_left[i]

        # Maximum height from index i to n-1
        def funright(i):
            if i == n-1:
                return height[n-1]
            
            if i in dp_right:
                return dp_right[i]
            
            dp_right[i] = max(funright(i+1), height[i])
            return dp_right[i]

        ans = 0

        for i in range(n):
            water = min(funleft(i), funright(i)) - height[i]
            ans += water
        
        return ans