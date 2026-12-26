// Problem: Sort Colors
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/sort-colors/
// Solved on: 2026-12-26T04:58:35.436Z

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0
        r = len(nums)-1
        c = 0

        while c <= r:
            if nums[c] == 0:
                nums[c], nums[l] = nums[l], nums[c]
                c += 1
                l += 1
            elif nums[c] == 2:
                nums[c], nums[r] = nums[r], nums[c]
                r -= 1
            else:
                c += 1
