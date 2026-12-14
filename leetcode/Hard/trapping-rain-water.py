// Problem: Trapping Rain Water
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/trapping-rain-water/
// Solved on: 2026-12-14T06:31:14.530Z

class Solution:
    def trap(self, height: list[int]) -> int:
        ans = 0
        prefix = list(accumulate(height, max))
        suffix = list(accumulate(height[::-1], max))[::-1]

        for i, height in enumerate(height):
            ans += max(0, min(prefix[i], suffix[i]) - height)

        return ans
        