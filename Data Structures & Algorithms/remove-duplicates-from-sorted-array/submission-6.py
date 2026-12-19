class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 0
        while i < len(nums)-1:
            curr = nums[i]
            while i + 1 < len(nums) and curr == nums[i+1]:
                del nums[i+1]
            i += 1
        return len(nums)