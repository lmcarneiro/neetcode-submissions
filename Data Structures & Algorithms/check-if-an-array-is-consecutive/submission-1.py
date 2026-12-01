class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        m = float("inf")
        M = float("-inf")

        for n in nums:
            m = min(m, n)
            M = max(M, n)

        return M - m == len(nums) - 1