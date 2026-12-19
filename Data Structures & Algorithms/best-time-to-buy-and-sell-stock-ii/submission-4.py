class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr = float('inf')
        res = 0

        for price in prices:
            if price < curr:
                curr = price
            else:
                res += (price-curr)
                curr = price
        return res