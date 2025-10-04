# Read input
n, m = map(int, input().split())

# Build graph
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

visited = [False] * (n + 1)
parent = [0] * (n + 1)
start = end = 0

# DFS - just walk through cities
def dfs(city, par):
    global start, end
    visited[city] = True
    
    for next_city in graph[city]:
        if next_city == par:  # Don't go back where we came from
            continue
        
        if visited[next_city]:  # Already been here - found cycle!
            start = next_city
            end = city
            return True
        
        parent[next_city] = city
        if dfs(next_city, city):
            return True
    
    return False

# Try each city
found = False
for i in range(1, n + 1):
    if not visited[i]:
        if dfs(i, 0):
            found = True
            break

if not found:
    print("IMPOSSIBLE")
else:
    # Build path from end back to start
    path = [start]  # Start with the cycle start
    c = end
    while c != start:
        path.append(c)
        c = parent[c]
    path.append(start)  # Close the loop
    
    print(len(path))
    print(*path)
