// Problem: Best Time to Buy and Sell Stock II
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
// Solved on: 2026-12-13T18:58:20.347Z

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = prices[0]
        profit = 0
        for i in prices[1:]:
            if i - buy > 0:
                profit += i - buy
                buy = i
            else:
                buy = min(buy, i)
        return profit
    
