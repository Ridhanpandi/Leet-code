# Last updated: 30/12/2026, 10:30:54
1class Solution:
2    def maxProfit(self, prices):
3        buy = prices[0]
4        profit = 0
5        for i in range(1, len(prices)):
6            if prices[i] < buy:
7                buy = prices[i]
8            elif prices[i] - buy > profit:
9                profit = prices[i] - buy
10        return profit