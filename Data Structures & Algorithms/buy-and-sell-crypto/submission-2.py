class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, best = 0, 0                          # l = buy day
        for r in range(1, len(prices)):         # r = sell day
            if prices[r] < prices[l]:
                l = r                           # cheaper day to buy
            else:
                best = max(best, prices[r] - prices[l])
        return best
            

        