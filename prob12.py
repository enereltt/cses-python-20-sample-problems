from collections import deque

def solve_labyrinth(n, m, grid):
    """
    Find shortest path from A to B in the labyrinth using BFS.
    Returns (found, length, path_string).
    """
    # Find start (A) and end (B) positions
    start = end = None
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'A':
                start = (i, j)
            elif grid[i][j] == 'B':
                end = (i, j)
    
    # BFS to find shortest path
    queue = deque([start])
    visited = [[False] * m for _ in range(n)]
    parent = [[None] * m for _ in range(n)]  # Store (prev_pos, direction)
    visited[start[0]][start[1]] = True
    
    # Directions: Up, Down, Left, Right
    directions = [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]
    
    while queue:
        i, j = queue.popleft()
        
        # Check if we reached the end
        if (i, j) == end:
            # Reconstruct path
            path = []
            curr = end
            while parent[curr[0]][curr[1]] is not None:
                prev_pos, direction = parent[curr[0]][curr[1]]
                path.append(direction)
                curr = prev_pos
            path.reverse()
            return True, len(path), ''.join(path)
        
        # Explore all 4 directions
        for di, dj, direction in directions:
            ni, nj = i + di, j + dj
            
            # Check if valid and not visited
            if 0 <= ni < n and 0 <= nj < m and not visited[ni][nj]:
                if grid[ni][nj] != '#':  # Can walk on '.', 'A', or 'B'
                    visited[ni][nj] = True
                    parent[ni][nj] = ((i, j), direction)
                    queue.append((ni, nj))
    
    # No path found
    return False, 0, ""


# Read input
n, m = map(int, input().split())
grid = []
for _ in range(n):
    grid.append(input().strip())

# Solve
found, length, path = solve_labyrinth(n, m, grid)

# Print result
if found:
    print("YES")
    print(length)
    print(path)
else:
    print("NO")