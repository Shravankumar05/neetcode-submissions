class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        num_set = set(i for i in range(1, len(nums)+2))
        return min(num_set - set(nums))