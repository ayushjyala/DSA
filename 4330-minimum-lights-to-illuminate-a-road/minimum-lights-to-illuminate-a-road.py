class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Record coverage intervals using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Build the prefix sum to know which positions are already visible
        visible = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                visible[i] = True

        # Step 2: Greedily place additional bulbs covering 3 positions each
        added = 0
        i = 0
        while i < n:
            if visible[i]:
                i += 1
            else:
                # Place bulb at i + 1 to cover i, i + 1, and i + 2
                added += 1
                i += 3

        return added