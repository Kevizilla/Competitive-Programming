// Problem: Merge Sorted Array
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/merge-sorted-array/
// Solved on: 2026-12-31T05:27:38.642Z

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        a, b, l = m-1, n-1, m+n-1

        while nums1[l] == 0 and b > -1:
            if nums1[a] <= nums2[b] or a == -1:
                nums1[l] = nums2[b]
                l-=1
                b-=1

            else:
                nums1[a], nums1[l] = nums1[l], nums1[a]
                l -= 1
                a -= 1