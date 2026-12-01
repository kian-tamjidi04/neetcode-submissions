class Solution:
    def climbStairs(self, n: int) -> int:
        # 1 way to get to 1st
        # 2 ways to get to 2nd
        # From this we can use recursion

        if n <= 2:
            return n

        x = [0] * (n + 1)
        x[1] = 1
        x[2] = 2

        for i in range(3, n + 1):
            x[i] = x[i-1] + x[i-2]
        
        return x[n]