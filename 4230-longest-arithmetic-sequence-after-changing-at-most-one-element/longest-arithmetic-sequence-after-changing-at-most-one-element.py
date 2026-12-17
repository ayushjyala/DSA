from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left_len = [1] * n
        left_diff: List[int | None] = [None] * n
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            if i >= 2 and left_diff[i - 1] == d:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2
            left_diff[i] = d

        right_len = [1] * n
        right_diff: List[int | None] = [None] * n
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            if i + 2 < n and right_diff[i + 1] == d:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2
            right_diff[i] = d

        ans = max(left_len)

        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right_len[i + 1] + 1)

            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    l_cnt = (
                        left_len[i - 1]
                        if (i == 1 or left_diff[i - 1] == d)
                        else 1
                    )
                    r_cnt = (
                        right_len[i + 1]
                        if (i + 1 == n - 1 or right_diff[i + 1] == d)
                        else 1
                    )
                    ans = max(ans, l_cnt + r_cnt + 1)

        return ans