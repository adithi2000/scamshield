# Best Time to Buy and Sell Stock — LeetCode #121 (Easy)
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
#
# prices[i] is a stock's price on day i. Choose one day to buy and a LATER day to sell.
# Return the maximum profit you can make. If no profit is possible, return 0.
#
# Pattern: sliding window (left = buy day, right = sell day)

# 1. you should buy at less price and sell at more price 
#2. never buy and sell on same day

def maxProfit(prices: list[int]) -> int:
        if len(prices) == 1:
            return 0
        left =0 
        buy = prices[left]
        best = 0
        for right in range(len(prices)):
            profit = prices[right] - prices[left]
            while profit < 0:
                left += 1
                profit = prices[right] - prices[left]
            buy = min(buy,prices[left])
            best = max(best , profit)
        return best
