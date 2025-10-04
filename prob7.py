# Read input
n, x = map(int, input().split())
prices = list(map(int, input().split()))
pages = list(map(int, input().split()))

# dp[i] = maximum pages we can get with total price i
dp = [0] * (x + 1)

# Process each book
for i in range(n):
    price = prices[i]
    page = pages[i]
    # Traverse backwards to avoid using the same book more than once
    for total in range(x, price - 1, -1):
        dp[total] = max(dp[total], dp[total - price] + page)

# Answer: maximum pages for total price at most x
print(dp[x])
