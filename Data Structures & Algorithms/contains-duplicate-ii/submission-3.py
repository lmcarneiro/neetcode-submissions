class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k >= len(nums):
            return len(set(nums)) != len(nums)
        for i in range(len(nums) - k + 1):
            if len(set(nums[i:i+k+1])) != len(nums[i:i+k+1]):
                return True

        return False