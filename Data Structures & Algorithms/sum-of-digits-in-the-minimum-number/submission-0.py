class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        val = min(nums)

        val = str(val)

        val = sum([int(d) for d in val])

        return 1 if val % 2 == 0 else 0
