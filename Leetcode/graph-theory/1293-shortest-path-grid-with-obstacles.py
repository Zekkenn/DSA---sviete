from collections import deque


class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        visited = set()
        deltas = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        n, m = len(grid), len(grid[0])
        distances = [[[-1] * (k + 1) for _ in range(m)] for _ in range(n)]
        distances[0][0][k] = 0

        q = deque([(0, 0, k)])
        while len(q) > 0:
            x, y, current_k = q.popleft()
            if x == len(grid) - 1 and y == len(grid[0]) - 1:
                return distances[x][y][current_k]

            for dx, dy in deltas:
                px, py = x + dx, y + dy
                if 0 <= px < len(grid) and 0 <= py < len(grid[0]):
                    new_k = current_k - grid[px][py]
                    if new_k >= 0 and (px, py, new_k) not in visited:
                        distances[px][py][new_k] = distances[x][y][current_k] + 1
                        q.append((px, py, new_k))
                        visited.add((px, py, new_k))

        return -1

