class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for i in range(numCourses)]
        for u, v in prerequisites:
            adj[v].append(u)

        visited = [0 for _ in range(numCourses)]
        for i in range(numCourses):
            if visited[i] != 0:
                continue

            stack = [i]
            while len(stack) > 0:
                u = stack.pop()

                if visited[u] == 1:
                    visited[u] = 2

                if visited[u] != 0:
                    continue

                stack.append(u)

                visited[u] = 1
                for v in adj[u]:
                    if visited[v] == 1:
                        return False
                    stack.append(v)

        return True
