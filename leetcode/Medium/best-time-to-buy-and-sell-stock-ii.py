// Problem: Best Time to Buy and Sell Stock II
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
// Solved on: 2026-12-13T18:59:50.398Z

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0

        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]

        return profit