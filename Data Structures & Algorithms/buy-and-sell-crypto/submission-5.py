class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_right = []
        # if len(prices) == 1:
        #     return 0
        curr = -1

        for i in range(len(prices)-1, -1, -1):
            max_right.append(curr)
            curr = max(curr, prices[i])
        
        res = 0
        for i, price in enumerate(prices):
            profit = max_right[len(prices)-1-i] - price
            res = max(res, profit)
        
        return res