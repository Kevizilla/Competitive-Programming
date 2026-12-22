// Problem: Best Sightseeing Pair
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/best-sightseeing-pair/
// Solved on: 2026-12-22T11:34:12.277Z

class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        n = len(values)
        l = 0
        r = 1
        ans = 0
        length = 0

        while r < n:
            cur = values[r] + values[l] + (l-r)
            length += 1
            ans = max(ans, cur)

            if values[l] - length  < values[r]:
                l = r
                length = 0
            r += 1

        return ans