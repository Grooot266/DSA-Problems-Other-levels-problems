class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        #Two Pointer method
        pf = 0 

        for i in range(1, len(prices)):
            if prices[i] > prices[i-1]:
                pf += prices[i] - prices[i-1]

        return pf