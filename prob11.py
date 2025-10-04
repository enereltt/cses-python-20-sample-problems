def count_rooms(n, m, grid):
    """
    Count number of rooms (connected floor regions) in the building.
    Uses DFS to mark all connected floor squares as visited.
    """
    visited = [[False] * m for _ in range(n)]
    rooms = 0
    
    def dfs(i, j):
        """Mark all floor squares connected to (i, j) as visited."""
        # Check boundaries and if already visited or wall
        if i < 0 or i >= n or j < 0 or j >= m:
            return
        if visited[i][j] or grid[i][j] == '#':
            return
        
        # Mark as visited
        visited[i][j] = True
        
        # Explore all 4 directions (up, down, left, right)
        dfs(i - 1, j)  # Up
        dfs(i + 1, j)  # Down
        dfs(i, j - 1)  # Left
        dfs(i, j + 1)  # Right
    
    # Check every square in the grid
    for i in range(n):
        for j in range(m):
            # If it's a floor and not visited, it's a new room
            if grid[i][j] == '.' and not visited[i][j]:
                dfs(i, j)  # Mark entire room as visited
                rooms += 1
    
    return rooms


# Read input
n, m = map(int, input().split())
grid = []
for _ in range(n):
    grid.append(input().strip())

# Calculate and print result
print(count_rooms(n, m, grid))