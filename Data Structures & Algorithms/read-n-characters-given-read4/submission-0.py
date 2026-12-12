# read4(buf4: List[str]) -> int is provided by the judge.
class Solution:
    def __init__(self):
        self.buf4 = [''] * 4
        self.index = self.size = 0

    def read(self, buf: List[str], n: int) -> int:
        written = 0
        while written < n:
            if self.index == self.size:
                self.size = read4(self.buf4)
                self.index = 0
                if self.size == 0:
                    break
            buf[written] = self.buf4[self.index]
            written += 1
            self.index += 1
        
        return written
