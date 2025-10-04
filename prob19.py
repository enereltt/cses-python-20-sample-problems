# Read input
n, m, q = map(int, input().split())

# Create distance table - start with infinity (no path)
dist = [[float('inf')] * (n + 1) for _ in range(n + 1)]

# Distance from city to itself is 0
for i in range(1, n + 1):
    dist[i][i] = 0

# Read all roads
for _ in range(m):
    a, b, c = map(int, input().split())
    # Two-way road - update both directions
    dist[a][b] = min(dist[a][b], c)  # Use min in case of duplicate roads
    dist[b][a] = min(dist[b][a], c)

# Floyd-Warshall - try all intermediate cities
for k in range(1, n + 1):  # Try using city k as intermediate
    for i in range(1, n + 1):  # From city i
        for j in range(1, n + 1):  # To city j
            # Is it shorter to go i -> k -> j?
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

# Answer queries
for _ in range(q):
    a, b = map(int, input().split())
    if dist[a][b] == float('inf'):
        print(-1)
    else:
        print(dist[a][b])