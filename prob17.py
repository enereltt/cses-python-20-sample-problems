from collections import deque

# Read input
n, m = map(int, input().split())
grid = []
for _ in range(n):
    grid.append(input().strip())

# Find start position and all monsters
start = None
monsters = []
for i in range(n):
    for j in range(m):
        if grid[i][j] == 'A':
            start = (i, j)
        elif grid[i][j] == 'M':
            monsters.append((i, j))

# BFS for monsters - find when each square is reached by a monster
monster_time = [[float('inf')] * m for _ in range(n)]
q = deque()

for mi, mj in monsters:
    monster_time[mi][mj] = 0
    q.append((mi, mj, 0))

while q:
    i, j, t = q.popleft()
    for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        ni, nj = i + di, j + dj
        if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] != '#':
            if monster_time[ni][nj] > t + 1:
                monster_time[ni][nj] = t + 1
                q.append((ni, nj, t + 1))

# BFS for player - find path to boundary that avoids monsters
player_time = [[float('inf')] * m for _ in range(n)]
parent = [[None] * m for _ in range(n)]
q = deque([(*start, 0)])
player_time[start[0]][start[1]] = 0

directions = [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]
end = None

while q:
    i, j, t = q.popleft()
    
    # Check if we reached boundary
    if i == 0 or i == n - 1 or j == 0 or j == m - 1:
        end = (i, j)
        break
    
    for di, dj, direction in directions:
        ni, nj = i + di, j + dj
        if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] != '#':
            # Can we reach this square before monsters?
            if player_time[ni][nj] > t + 1 and monster_time[ni][nj] > t + 1:
                player_time[ni][nj] = t + 1
                parent[ni][nj] = (i, j, direction)
                q.append((ni, nj, t + 1))

# Check if we found a path
if end is None:
    print("NO")
else:
    # Build path
    path = []
    i, j = end
    while parent[i][j] is not None:
        pi, pj, direction = parent[i][j]
        path.append(direction)
        i, j = pi, pj
    
    path.reverse()
    print("YES")
    print(len(path))
    print(''.join(path))