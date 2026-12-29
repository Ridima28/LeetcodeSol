class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph = defaultdict(list)

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)


        return max(graph, key=lambda k: len(graph[k]))