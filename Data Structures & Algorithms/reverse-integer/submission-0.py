class Solution:
    def reverse(self, x: int) -> int:
        max_int = (2**31 - 1) // 10

        res = 0
        while x:
            digit = int(math.fmod(x, 10))
            x = int(x / 10)
            if res > max_int or (res == max_int and digit > 7):
                return 0
            if res < -max_int or (res == -max_int and digit > 8):
                return 0
            res = (res * 10) + digit
        
        return res