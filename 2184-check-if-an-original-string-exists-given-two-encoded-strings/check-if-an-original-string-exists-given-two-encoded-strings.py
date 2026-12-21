from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        def parse_lengths(s: str, start: int):
            val = 0
            for k in range(start, min(start + 3, len(s))):
                if not s[k].isdigit():
                    break
                val = val * 10 + int(s[k])
                yield k + 1, val

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == m and j == n:
                return diff == 0

            # s1 has surplus wildcard length; advance s2 to absorb it
            if diff > 0:
                if j < n and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)
                if j < n and s2[j].isdigit():
                    return any(
                        dfs(i, nxt, diff - val)
                        for nxt, val in parse_lengths(s2, j)
                    )
                return False

            # s2 has surplus wildcard length; advance s1 to absorb it
            if diff < 0:
                if i < m and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)
                if i < m and s1[i].isdigit():
                    return any(
                        dfs(nxt, j, diff + val)
                        for nxt, val in parse_lengths(s1, i)
                    )
                return False

            # diff == 0: both sides are aligned
            if i < m and j < n and s1[i].isalpha() and s2[j].isalpha():
                return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

            if i < m and s1[i].isdigit():
                if any(dfs(nxt, j, val) for nxt, val in parse_lengths(s1, i)):
                    return True

            if j < n and s2[j].isdigit():
                if any(dfs(i, nxt, -val) for nxt, val in parse_lengths(s2, j)):
                    return True

            return False

        return dfs(0, 0, 0)