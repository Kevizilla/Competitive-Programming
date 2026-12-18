// Problem: Partition Array into Disjoint Intervals
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/partition-array-into-disjoint-intervals/
// Solved on: 2026-12-18T09:36:26.834Z

from itertools import accumulate

class Solution:
    def partitionDisjoint(self, nums: list[int]) -> int:
        prefix = list(accumulate(nums, max))
        suffix = list(accumulate(nums[::-1], min))[::-1]

        for i in range(len(nums) - 1):
            if prefix[i] <= suffix[i + 1]:
                return i + 1