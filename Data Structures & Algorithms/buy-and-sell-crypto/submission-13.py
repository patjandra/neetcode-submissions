class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # iterate once
        # maintain the lowest integer seen so far to be buying price
        # compute profit and each iteration and compare to maxProfit so far

        maxProfit = 0
        buy = prices[0]

        for sell in prices:
            if sell > buy:
                maxProfit = max(maxProfit, sell - buy)
            else:
                buy = sell
        
        return maxProfit