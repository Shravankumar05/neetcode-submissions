class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        
        mid = len(nums)//2
        L = self.sortArray(nums[:mid])
        R = self.sortArray(nums[mid:])

        i = 0
        j = 0
        res = []
        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                res.append(L[i])
                i += 1
            else:
                res.append(R[j])
                j += 1
        
        while i < len(L):
            res.append(L[i])
            i += 1
        
        while j < len(R):
            res.append(R[j])
            j += 1
        
        return res