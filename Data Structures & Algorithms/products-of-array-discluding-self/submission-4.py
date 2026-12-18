class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        curr = 1
        
        for num in nums:
            left.append(curr)
            curr *= num
        
        right = []
        curr = 1

        for i in range(len(nums)-1, -1, -1):
            right.append(curr)
            curr *= nums[i]
        
        res = []

        for i in range(len(nums)):
            res.append(left[i] * right[len(nums)-1-i])
        
        return res