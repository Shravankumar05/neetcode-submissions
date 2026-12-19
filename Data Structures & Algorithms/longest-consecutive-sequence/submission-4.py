class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        num_set = set(nums)

        for num in nums:
            if num-1 in num_set:
                continue
            offset = 0
            while offset + num in num_set:
                offset += 1
            res = max(offset, res)
        
        return res