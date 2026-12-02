class Solution:
    def isHappy(self, n: int) -> bool:
        n = str(n)
        seen = set()
        
        while n != 1:
            n = [int(d) ** 2 for d in n]
            n = sum(n)
            if n in seen:
                return False
            seen.add(n)
            if n != 1:
                n = str(n)
                

        return True