class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        curr_sum = 0
        prefixes = {0:1}

        for num in nums:
            curr_sum += num
            target = curr_sum - k
            if target in prefixes:
                res += prefixes[target]
            if curr_sum in prefixes:
                prefixes[curr_sum] += 1
            else:
                prefixes[curr_sum] = 1
        
        return res