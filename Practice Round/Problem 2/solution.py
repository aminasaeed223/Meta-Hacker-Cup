# Meta Hacker Cup 2025 - Problem "Zone In"
# Reads input from 'input.txt' and writes output to 'output1.txt'

import sys
from collections import deque

def solve_one(R, C, S, grid):
    INF = 10**9
    dist = [[INF]*C for _ in range(R)]
    q = deque()

    # Step 1: initialize sources (walls and boundaries)
    for i in range(R):
        for j in range(C):
            if grid[i][j] == '#':
                dist[i][j] = 0
                q.append((i, j))
    # boundary cells (edges of grid)
    for i in range(R):
        for j in (0, C-1):
            if grid[i][j] == '.' and dist[i][j] > 1:
                dist[i][j] = 1
                q.append((i, j))
    for j in range(C):
        for i in (0, R-1):
            if grid[i][j] == '.' and dist[i][j] > 1:
                dist[i][j] = 1
                q.append((i, j))

    # Step 2: BFS to compute min distance to nearest obstacle or wall
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]
    while q:
        i, j = q.popleft()
        d = dist[i][j]
        for di, dj in dirs:
            ni, nj = i + di, j + dj
            if 0 <= ni < R and 0 <= nj < C and grid[ni][nj] == '.':
                if dist[ni][nj] > d + 1:
                    dist[ni][nj] = d + 1
                    q.append((ni, nj))

    # Step 3: Mark safe cells (distance >= S + 1)
    need = S + 1
    safe = [[False]*C for _ in range(R)]
    for i in range(R):
        for j in range(C):
            if grid[i][j] == '.' and dist[i][j] >= need:
                safe[i][j] = True

    # Step 4: Find largest connected safe area
    visited = [[False]*C for _ in range(R)]
    best = 0
    for i in range(R):
        for j in range(C):
            if safe[i][j] and not visited[i][j]:
                size = 0
                dq = deque()
                dq.append((i, j))
                visited[i][j] = True
                while dq:
                    x, y = dq.popleft()
                    size += 1
                    for di, dj in dirs:
                        nx, ny = x + di, y + dj
                        if 0 <= nx < R and 0 <= ny < C and safe[nx][ny] and not visited[nx][ny]:
                            visited[nx][ny] = True
                            dq.append((nx, ny))
                best = max(best, size)
    return best


def main():
    # Read input from input.txt
    with open("input.txt", "r") as f:
        data = f.read().strip().split()

    it = iter(data)
    T = int(next(it))
    out_lines = []

    for case in range(1, T + 1):
        R = int(next(it))
        C = int(next(it))
        S = int(next(it))
        grid = [next(it) for _ in range(R)]
        ans = solve_one(R, C, S, grid)
        out_lines.append(f"Case #{case}: {ans}")

    # Write output to output1.txt
    with open("output1.txt", "w") as f:
        f.write("\n".join(out_lines))


if __name__ == "__main__":
    main()
