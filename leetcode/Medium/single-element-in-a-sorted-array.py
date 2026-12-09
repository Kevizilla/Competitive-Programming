// Problem: Single Element in a Sorted Array
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/single-element-in-a-sorted-array/
// Solved on: 2026-12-09T13:55:13.885Z

class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
        n = len(nums)
        l = 0
        r = n - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] == nums[mid + 1]:
                length = mid + 1 - l + 1
                if length % 2 == 0:
                    l = mid + 2
                else:
                    r = mid - 1
            elif nums[mid] == nums[mid - 1]:
                length = r - (mid - 1) + 1
                if length % 2 == 0:
                    r = mid - 2
                else:
                    l = mid + 1
            else:
                return nums[mid]
        return nums[l]
