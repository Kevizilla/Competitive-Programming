// Problem: Sum of All Odd Length Subarrays
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/sum-of-all-odd-length-subarrays/
// Solved on: 2026-12-21T21:26:46.679Z

class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n = len(arr)
        ans = 0

        for i in range(n):
            count = (i + 1) * (n - i)
            ans += arr[i] * ((count + 1) // 2)

        return ans