class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: List[List[int]]) -> List[int]:
        parents = [0 for _ in range(n)]

        for u, v in edges:
            parents[v] += 1

        return [u for u, count in enumerate(parents) if count == 0]