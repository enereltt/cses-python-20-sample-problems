MOD = 10**9 + 7

# Read input
n = int(input())
grid = [input() for _ in range(n)]

# dp[i][j] = number of ways to reach cell (i, j)
dp = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        if grid[i][j] == '*':
            dp[i][j] = 0  # can't step on a trap
        elif i == 0 and j == 0:
            dp[i][j] = 1  # starting cell
        else:
            # number of ways = from top + from left
            if i > 0:
                dp[i][j] += dp[i-1][j]
            if j > 0:
                dp[i][j] += dp[i][j-1]
            dp[i][j] %= MOD  # take modulo

# print number of paths to bottom-right corner
print(dp[n-1][n-1])