import random
from collections import deque

def generate_maze(n, m):
    maze = [[1]*m for _ in range(n)]
    def carve(x, y):
        dirs = [(2,0), (-2,0), (0,2), (0,-2)]
        random.shuffle(dirs)
        for dx, dy in dirs:
            nx, ny = x+dx, y+dy
            if 1 <= nx < n-1 and 1 <= ny < m-1 and maze[nx][ny] == 1:
                maze[x+dx//2][y+dy//2] = 0
                maze[nx][ny] = 0
                carve(nx, ny)
    maze[1][1] = 0
    carve(1,1)
    return maze

def bfs(maze, start, end):
    n, m = len(maze), len(maze[0])
    q = deque([(start, [start])])
    visited = {start}
    while q:
        (x,y), path = q.popleft()
        if (x,y) == end:
            return path
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < n and 0 <= ny < m and maze[nx][ny] == 0 and (nx,ny) not in visited:
                visited.add((nx,ny))
                q.append(((nx,ny), path+[(nx,ny)]))
    return None

# Example run
maze = generate_maze(7,7)
for row in maze:
    print(''.join(['#' if cell else '.' for cell in row]))
print("Path found:", bfs(maze, (1,1), (5,5)))
