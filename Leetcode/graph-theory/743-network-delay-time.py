import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))

        distances = [float('inf') for _ in range(n + 1)]
        heap = [(0, k)]
        distances[k] = 0
        while len(heap) > 0:
            current_w, u = heapq.heappop(heap)

            if current_w > distances[u]:
                continue

            for v, w in adj[u]:
                dist = current_w + w
                if distances[v] > dist:
                    distances[v] = dist
                    heapq.heappush(heap, (dist, v))
        ans = max(distances[1:])
        return -1 if ans == float('inf') else ans
