class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        i = j = 0
        while i < n and j < m:
            if s[i] == t[j]:
                i += 1
            j += 1
        if i == n:
            return True

        pref = [m] * n
        pref[0] = -1
        j = 0
        for i in range(1, n):
            while j < m and t[j] != s[i - 1]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        suff = [-1] * n
        suff[n - 1] = m
        j = m - 1
        for i in range(n - 2, -1, -1):
            while j >= 0 and t[j] != s[i + 1]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(n):
            if pref[i] != m and suff[i] != -1 and suff[i] - pref[i] >= 2:
                return True

        return False