import heapq

# Read input
n, m = map(int, input().split())

# Build graph - store flights from each city
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))  # From city a to city b with cost c

# Dijkstra's algorithm - find shortest path from city 1 to all cities
dist = [float('inf')] * (n + 1)  # Distance to each city
dist[1] = 0  # Distance to starting city is 0

# Priority queue: (distance, city)
pq = [(0, 1)]  # Start from city 1 with distance 0

while pq:
    d, city = heapq.heappop(pq)
    
    # Skip if we already found a better path
    if d > dist[city]:
        continue
    
    # Check all flights from this city
    for next_city, cost in graph[city]:
        new_dist = d + cost
        
        # If we found a shorter path, update it
        if new_dist < dist[next_city]:
            dist[next_city] = new_dist
            heapq.heappush(pq, (new_dist, next_city))

# Print distances from city 1 to all cities
print(*dist[1:n+1])