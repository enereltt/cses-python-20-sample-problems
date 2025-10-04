from collections import deque

# Read input
n, m = map(int, input().split())

# Build graph - who connects to who
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# BFS - explore step by step
q = deque([1])  # Start from computer 1
visited = [False] * (n + 1)
parent = [0] * (n + 1)  # Remember who we came from

visited[1] = True

# Keep exploring until queue is empty
while q:
    comp = q.popleft()
    
    # Did we reach computer n? Build the path!
    if comp == n:
        path = []
        c = n
        # Go backwards from n to 1 using parents
        while c != 0:
            path.append(c)
            c = parent[c]
        
        path.reverse()  # Flip it to get 1 to n
        print(len(path))
        print(*path)  # Print all numbers separated by space
        exit()
    
    # Check all neighbors
    for next_comp in graph[comp]:
        if not visited[next_comp]:
            visited[next_comp] = True
            parent[next_comp] = comp  # Remember we came from 'comp'
            q.append(next_comp)

# If we get here, no path exists
print("IMPOSSIBLE")