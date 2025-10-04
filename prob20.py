from collections import deque

# Read input
n, m = map(int, input().split())

# Build graph
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, x = map(int, input().split())
    graph[a].append((b, x))

# Find maximum score to each room (opposite of shortest path)
score = [-float('inf')] * (n + 1)
score[1] = 0

# Relax edges n-1 times (like Bellman-Ford but for max)
for _ in range(n - 1):
    for room in range(1, n + 1):
        if score[room] == -float('inf'):
            continue
        for next_room, points in graph[room]:
            if score[room] + points > score[next_room]:
                score[next_room] = score[room] + points

# Check for positive cycles reachable from room 1 and can reach room n
# Do one more round - if scores still increase, there's a positive cycle
in_cycle = [False] * (n + 1)

for _ in range(n):
    for room in range(1, n + 1):
        if score[room] == -float('inf'):
            continue
        for next_room, points in graph[room]:
            if score[room] + points > score[next_room]:
                score[next_room] = score[room] + points
                in_cycle[next_room] = True
            if in_cycle[room]:
                in_cycle[next_room] = True

# Check if room n is affected by positive cycle
if in_cycle[n]:
    print(-1)
else:
    print(score[n])