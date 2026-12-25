// Problem: Sort Colors
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/sort-colors/
// Solved on: 2026-12-25T11:57:26.563Z

from collections import Counter


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        fq = Counter(nums)

        for i in range(fq[0]):
            nums[i] = 0
        for i in range(fq[0], fq[0] + fq[1] ):
            nums[i] = 1
        for i in range(fq[1]+fq[0], fq[1] + fq[2]+fq[0]):
            nums[i] = 2
