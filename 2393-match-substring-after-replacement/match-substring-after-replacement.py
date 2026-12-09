from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        can_map = defaultdict(set)
        for old_c, new_c in mappings:
            can_map[old_c].add(new_c)

        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            matched = True
            for offset in range(m):
                src = sub[offset]
                dst = s[start + offset]
                if src != dst and dst not in can_map[src]:
                    matched = False
                    break
            if matched:
                return True

        return False