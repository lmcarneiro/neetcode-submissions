class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize > 0:
            return False

        hand.sort()
        count = Counter(hand)
        group = 0

        for c in hand:
            if count[c]:
                for i in range(c, c + groupSize):
                    if not count[i]:
                        return False
                    count[i] -= 1
        
        return True
