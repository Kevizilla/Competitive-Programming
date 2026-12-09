// Problem: Single Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/single-number/
// Solved on: 2026-12-09T16:11:14.511Z

from collections import Counter


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        fq = Counter(nums)
        for i in fq:
            if fq[i] == 1:
                return i