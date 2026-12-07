class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0
        removed = 0

        for i in range(len(nums)):
            if i != 0 and nums[i - 1 - removed] == nums[i - removed]:
                nums.pop(i - removed)
                removed += 1
            else:
                k += 1
        
        return k
