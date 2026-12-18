from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums)+2)]
        x = Counter(nums)

        for key, value in x.items():
            freq[value].append(key)
        
        res = []
        for i in range(len(freq)-1, -1, -1):
            for num in freq[i]:
                if len(res) == k:
                    return res
                res.append(num)
    
        return res