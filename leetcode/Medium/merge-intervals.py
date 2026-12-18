// Problem: Merge Intervals
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/merge-intervals/
// Solved on: 2026-12-18T09:07:17.574Z

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        ans = []
        intervals.sort(key=lambda x: x[0])
        l_prev, r_prev = intervals[0]


        for i in intervals[1:]:
            l, r = i
            if l <= r_prev:
                r_prev = max(r, r_prev)
            else:
                ans.append([l_prev, r_prev])
                l_prev = l
                r_prev = r

        if len(ans) == 0 or ans[-1] != [l_prev, r_prev]:
            ans.append([l_prev, r_prev])

        return ans
