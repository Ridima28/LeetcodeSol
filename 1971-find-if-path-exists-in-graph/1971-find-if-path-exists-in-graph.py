from collections import defaultdict
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:

        graph = defaultdict(list)

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        seen = set()

        seen.add(source)

        def dfs(i):
            if i == destination:
                return True

            for neig in graph[i]:
                if neig not in seen:
                    seen.add(neig)

                    if dfs(neig):
                        return True
            return False
        return dfs(source)
