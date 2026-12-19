class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = {0:1}
        res = 0
        curr_sum = 0

        for num in nums:
            curr_sum += num
            target = curr_sum - k
            if target in prefix_sum:
                res += prefix_sum[target]
            if curr_sum in prefix_sum:
                prefix_sum[curr_sum] += 1
            else:
                prefix_sum[curr_sum] = 1
        
        return res