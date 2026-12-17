class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        x = {}

        for num in nums:
            if num in x:
                x[num] += 1
            else:
                x[num] = 1
            
            if x[num] > len(nums)//2:
                return num
        
        return