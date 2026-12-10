class TwoSum:
    def __init__(self):
        self.nums = {}
    def add(self, number: int) -> None:
        self.nums[number] = 1 + self.nums.get(number, 0)
    def find(self, value: int) -> bool:
        for n in self.nums:
            if value - n in self.nums:
                if value - n == n and self.nums[value - n] < 2:
                    continue
                return True
        return False
