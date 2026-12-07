class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        # Convert to a list so we can mark placed buckets (e.g., with 'B')
        arr = list(hamsters)
        buckets = 0
        
        for i in range(n):
            if arr[i] == 'H':
                # 1. Already fed by a bucket on its left
                if i > 0 and arr[i - 1] == 'B':
                    continue
                
                # 2. Greedily place a bucket on the right (i + 1) to potentially feed i + 2
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    buckets += 1
                # 3. Otherwise, place a bucket on the left (i - 1)
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    buckets += 1
                # 4. Trapped hamster
                else:
                    return -1
                    
        return buckets