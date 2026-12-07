class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        
        maxprof = 0
        l, r, best = 0, 0, 0

        for i in range(len(prices)-1):
            r += 1
            if prices[r] - prices[l] > best:
                best = prices[r] - prices[l]

            if prices[l] > prices[r]:
                l = r
        
        return best
            

        