class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize > 0:
            return False

        hand.sort()
        counts = Counter(hand)
        group = 0

        for c in hand:
            start = c
            while counts[start - 1]:
                start -= 1
            while start <= c:
                while counts[start]:
                    for i in range(start, start + groupSize):
                        if not counts[i]:
                            return False
                        counts[i] -= 1
                start += 1
        
        return True
