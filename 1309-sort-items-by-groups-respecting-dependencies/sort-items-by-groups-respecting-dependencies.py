from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(next_group)]
        group_indegree = [0] * next_group

        for curr in range(n):
            g_curr = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                g_prev = group[prev]
                if g_prev != g_curr and g_curr not in group_adj[g_prev]:
                    group_adj[g_prev].add(g_curr)
                    group_indegree[g_curr] += 1

        def topo_sort(adj, indegree: list[int], total: int) -> list[int]:
            q = deque(i for i in range(total) if indegree[i] == 0)
            order: list[int] = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == total else []

        group_order = topo_sort(group_adj, group_indegree, next_group)
        if not group_order:
            return []

        item_order = topo_sort(item_adj, item_indegree, n)
        if not item_order:
            return []

        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(grouped_items[g])
        return result