class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r1, c1 = r, c

                    # Expand right to find rightmost column of this rectangle
                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    # Expand down to find bottommost row of this rectangle
                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    # Mark the entire rectangle as visited (0)
                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            land[i][j] = 0

                    res.append([r1, c1, r2, c2])

        return res