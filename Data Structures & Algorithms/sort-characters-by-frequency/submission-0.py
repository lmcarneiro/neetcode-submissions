class Solution:
    def frequencySort(self, s: str) -> str:
        counts = {}
        heap = []

        for c in s:
            counts[c] = 1 + counts.get(c, 0)
            heapq.heappush(heap, (-counts[c], c))
        
        res = ""
        while heap:
            count, c = heapq.heappop(heap)
            if c in counts:
                res += c * -count
                del counts[c]
        
        return res