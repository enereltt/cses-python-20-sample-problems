def edit_distance(s1, s2):
    """
    Calculate minimum edit distance between two strings.
    
    Uses dynamic programming:
    dp[i][j] = minimum edits to transform s1[0..i-1] into s2[0..j-1]
    """
    n = len(s1)
    m = len(s2)
    
    # Create DP table
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Base cases:
    # Transform empty string to s2[0..j-1] requires j insertions
    for j in range(m + 1):
        dp[0][j] = j
    
    # Transform s1[0..i-1] to empty string requires i deletions
    for i in range(n + 1):
        dp[i][0] = i
    
    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                # Characters match, no operation needed
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # Take minimum of three operations:
                # 1. Replace: dp[i-1][j-1] + 1
                # 2. Delete from s1: dp[i-1][j] + 1
                # 3. Insert into s1: dp[i][j-1] + 1
                dp[i][j] = min(
                    dp[i - 1][j - 1] + 1,  # Replace
                    dp[i - 1][j] + 1,      # Delete
                    dp[i][j - 1] + 1       # Insert
                )
    
    return dp[n][m]


# Read input
s1 = input().strip()
s2 = input().strip()

# Calculate and print result
print(edit_distance(s1, s2))