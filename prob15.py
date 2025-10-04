from collections import deque

# Read input
n, m = map(int, input().split())

# Build graph - who is friends with who
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# Assign teams: 0 = not assigned, 1 = team 1, 2 = team 2
team = [0] * (n + 1)

# Try to assign teams using BFS
def bfs(start):
    q = deque([start])
    team[start] = 1  # Put first pupil in team 1
    
    while q:
        pupil = q.popleft()
        
        # Check all friends
        for friend in graph[pupil]:
            if team[friend] == 0:
                # Not assigned yet - put in opposite team
                team[friend] = 3 - team[pupil]  # If pupil=1, friend=2; if pupil=2, friend=1
                q.append(friend)
            elif team[friend] == team[pupil]:
                # Friend in same team - IMPOSSIBLE!
                return False
    
    return True

# Process all pupils (graph might have separate groups)
for pupil in range(1, n + 1):
    if team[pupil] == 0:
        if not bfs(pupil):
            print("IMPOSSIBLE")
            exit()

# Print teams
print(*team[1:n+1])