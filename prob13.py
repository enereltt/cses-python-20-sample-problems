# Read input
n, m = map(int, input().split())

# Build graph (who is connected to who)
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# Find all separate groups of cities
visited = [False] * (n + 1)
groups = []  # Each group is a list of cities

def dfs(city, group):
    """Visit all cities connected to this city."""
    visited[city] = True
    group.append(city)
    for neighbor in graph[city]:
        if not visited[neighbor]:
            dfs(neighbor, group)

# Find each group
for city in range(1, n + 1):
    if not visited[city]:
        group = []
        dfs(city, group)
        groups.append(group)

# Connect the groups - need (number of groups - 1) roads
print(len(groups) - 1)

# Connect each group to the previous group
for i in range(1, len(groups)):
    # Use last city of previous group and first city of current group
    print(groups[i-1][-1], groups[i][0])