class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers)-1

        while left < right:
            currsum = numbers[left] + numbers[right]
            if currsum == target:
                break
            elif currsum > target:
                right -= 1
            elif currsum < target:
                left += 1
        
        return [left+1, right+1]