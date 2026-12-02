from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in pairs:
            union(a, b)

        component_indices: dict[int, list[int]] = defaultdict(list)
        component_chars: dict[int, list[str]] = defaultdict(list)

        for i, ch in enumerate(s):
            root = find(i)
            component_indices[root].append(i)
            component_chars[root].append(ch)

        result = [""] * n
        for root, indices in component_indices.items():
            chars = sorted(component_chars[root])
            for idx, ch in zip(indices, chars):
                result[idx] = ch

        return "".join(result)