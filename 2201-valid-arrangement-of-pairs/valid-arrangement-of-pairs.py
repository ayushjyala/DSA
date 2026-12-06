from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        diff = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            diff[u] += 1
            diff[v] -= 1

        start = pairs[0][0]
        for node, balance in diff.items():
            if balance == 1:
                start = node
                break

        path = []

        def dfs(u: int) -> None:
            while adj[u]:
                v = adj[u].pop()
                dfs(v)
                path.append([u, v])

        dfs(start)
        path.reverse()
        return path