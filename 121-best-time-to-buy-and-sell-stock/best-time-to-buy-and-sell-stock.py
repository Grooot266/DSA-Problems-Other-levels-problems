class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        #Two Pointer methods
        #Initialize pointers 
        n = len(prices) #No of days
        min_prf = prices[0] #Lowest price
        ans = 0 #best price till found
        for i in range(1,n):    #Looping each day present in the list
            curr_prf = prices[i] - min_prf      #Profit if sell today, bought at the cheapest earlier price
            ans = max(curr_prf,ans) #Todays best price so far
            min_prf = min(min_prf,prices[i])    #If today's price is the lowest yet, it becomes the new buying price for the days that follow

        return ans #returning best profit