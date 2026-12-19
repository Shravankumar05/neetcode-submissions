class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        nums1 = nums[:]

        n = len(nums)
        k %= n

        for i in range(n):
            nums[i] = nums1[(i-k) % n]