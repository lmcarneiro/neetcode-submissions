class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        idx_map = {}
        for i, c in enumerate(s):
            if c in idx_map:
                idx_map[c][1] = i
            else:
                idx_map[c] = [i, i]

        intervals = list(idx_map.values())
        res = [intervals[0]]
        for start, end in intervals[1:]:
            last_end = res[-1][1]
            if start <= last_end:
                res[-1][1] = max(last_end, end)
            else:
                res.append([start, end])
                
        return [end + 1 - start for start, end in res]