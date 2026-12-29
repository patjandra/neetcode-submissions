class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # iterate once
        # maintain the lowest integer seen so far to be buying price
        # compute profit and each iteration and compare to maxProfit so far

        maxProfit = 0
        buy = prices[0]

        for price in prices:
            maxProfit = max(maxProfit, price - buy)
            buy = min(buy, price)
        
        return maxProfit