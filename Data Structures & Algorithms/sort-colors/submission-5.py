class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeros = [0 for num in nums if num == 0]
        ones = [1 for num in nums if num == 1]
        twos = [2 for num in nums if num == 2]

        nums[:] = zeros + ones + twos