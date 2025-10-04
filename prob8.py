MOD = 10**9 + 7

def count_arrays(n, m, arr):
    # dp[i][v] = number of ways to fill positions 0..i where position i has value v
    # We'll use two arrays to save space: prev and curr
    
    # Initialize for position 0
    prev = [0] * (m + 1)  # prev[v] = ways to have value v at previous position
    
    if arr[0] == 0:
        # First element can be any value from 1 to m
        for v in range(1, m + 1):
            prev[v] = 1
    else:
        # First element is fixed
        prev[arr[0]] = 1
    
    # Fill for each position from 1 to n-1
    for i in range(1, n):
        curr = [0] * (m + 1)  # Current position possibilities
        
        if arr[i] == 0:
            # Unknown value - try all values from 1 to m
            for v in range(1, m + 1):
                # For value v, we can come from v-1, v, or v+1
                if v - 1 >= 1:
                    curr[v] = (curr[v] + prev[v - 1]) % MOD
                curr[v] = (curr[v] + prev[v]) % MOD
                if v + 1 <= m:
                    curr[v] = (curr[v] + prev[v + 1]) % MOD
        else:
            # Fixed value
            v = arr[i]
            if v - 1 >= 1:
                curr[v] = (curr[v] + prev[v - 1]) % MOD
            curr[v] = (curr[v] + prev[v]) % MOD
            if v + 1 <= m:
                curr[v] = (curr[v] + prev[v + 1]) % MOD
        
        prev = curr  # Move to next position
    
    # Sum all possibilities at the last position
    result = sum(prev) % MOD
    return result


# Read input
n, m = map(int, input().split())
arr = list(map(int, input().split()))

# Calculate and print result
print(count_arrays(n, m, arr))