class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_len = 0
        l, r = 0, 0
        total = 0

        while r < len(nums):
            total += nums[r]

            while total >= target:
                diff = r - l + 1
                min_len = min(min_len, diff) if min_len > 0 else diff
                total -= nums[l]
                l += 1
            
            r += 1

        return min_len