class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [ [] for i in range(numCourses) ]
        for u, v in prerequisites:
            adj[v].append(u)

        visited = [ 0 for i in range(numCourses) ]
        def dfs(u):
            visited[u] = 1
            clean = True
            for v in adj[u]:
                if visited[v] == 1:
                    return False
                elif visited[v] == 0:
                    clean = clean and dfs(v)

            visited[u] = 2
            return clean

        for i in range(numCourses):
            if visited[i] == 0:
                cycle = dfs(i)
                if not cycle:
                    return False

        return True
