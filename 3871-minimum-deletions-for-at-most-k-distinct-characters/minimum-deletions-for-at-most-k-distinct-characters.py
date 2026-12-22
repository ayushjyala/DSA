from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        extra = len(freqs) - k
        if extra <= 0:
            return 0
        return sum(freqs[:extra])