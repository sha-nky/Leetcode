class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        for node in graph:
            if len(graph[node]) > 1:
                return node
