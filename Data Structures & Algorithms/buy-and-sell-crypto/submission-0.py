class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        iday = 0
        profit = 0

        for i in range(len(prices)):
            if(prices[i] < prices[iday]):
                iday = i
            else:
                profit = max(profit, prices[i] - prices[iday])

        return profit
