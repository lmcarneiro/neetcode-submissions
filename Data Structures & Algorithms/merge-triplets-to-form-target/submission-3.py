class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        valid = set()

        for t in triplets:
            bad = False
            for i in range(3):
                if t[i] > target[i]:
                    bad = True
                    break
            if bad:
                continue
            
            for i, v in enumerate(t):
                if v == target[i]:
                    valid.add(i)
        
        return len(valid) == 3