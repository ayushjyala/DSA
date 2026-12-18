class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        suff_cost = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suff_cost[i] = suff_cost[i + 1] + cost[i]

        INF = 10**30
        dp = [INF] * (n + 1)
        dp[n] = 0

        for l in range(n - 1, -1, -1):
            best = INF
            base = k * suff_cost[l]
            for r in range(l, n):
                cur = (pref_nums[r + 1] * (pref_cost[r + 1] - pref_cost[l])) + dp[r + 1]
                if base + cur < best:
                    best = base + cur
            dp[l] = best

        return dp[0]